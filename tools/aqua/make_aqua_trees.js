/**
 * Sign Pathway templates and PathwayRuns with AquaTree (Aqua Protocol v3.2).
 *
 * Sidecar: <artifact>.aqua.json  (genesis file revision + did:key signature)
 * Index:   collaboration/20260812-session/aqua-trees-index.yaml
 *
 * Honesty: local did:key. No TSA witness. Signing key is keys/aqua-signing.did.json (gitignored).
 */
const aqua = require("aqua-js-sdk");
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const Aquafier = aqua.default || aqua.Aquafier;
const isErr = aqua.isErr;

const REPO = path.resolve(__dirname, "../..");
const KEYS = path.join(REPO, "keys", "aqua-signing.did.json");
const INDEX = "collaboration/20260812-session/aqua-trees-index.yaml";

const SKIP_DIR = new Set(["node_modules", ".venv", "dist", "cf-pages", "__pycache__", ".git"]);

function loadCredentials() {
  if (fs.existsSync(KEYS)) return JSON.parse(fs.readFileSync(KEYS, "utf-8"));
  const did_key = crypto.randomBytes(32).toString("hex");
  const creds = {
    mnemonic: "",
    nostr_sk: "",
    did_key,
    alchemy_key: "",
    witness_eth_network: "",
    witness_method: "did",
  };
  fs.mkdirSync(path.dirname(KEYS), { recursive: true });
  fs.writeFileSync(KEYS, JSON.stringify(creds, null, 2) + "\n");
  return creds;
}

function walk(dir, acc) {
  if (!fs.existsSync(dir)) return acc;
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    if (SKIP_DIR.has(ent.name) || ent.name.startsWith(".")) continue;
    const abs = path.join(dir, ent.name);
    if (ent.isDirectory()) walk(abs, acc);
    else acc.push(abs);
  }
  return acc;
}

function isPathwayYaml(rel, abs) {
  if (!rel.endsWith(".yaml") || rel.endsWith(".aqua.json")) return false;
  const norm = rel.replaceAll("\\", "/");
  if (norm.includes("/pathways/") && !norm.endsWith("pathways-index.yaml")) return true;
  if (norm.endsWith("pathways-index.yaml")) return true;
  if (norm === "collaboration/20260812-session/pathways-census.yaml") return true;
  return false;
}

function isRunJson(rel) {
  const norm = rel.replaceAll("\\", "/");
  return norm.includes("/pathway-runs/") && norm.endsWith(".json") && !norm.endsWith(".aqua.json");
}

function targets() {
  const files = walk(REPO, []);
  const out = [];
  for (const abs of files) {
    const rel = path.relative(REPO, abs);
    if (rel.startsWith("tools/portal/cf-pages/")) continue;
    if (isPathwayYaml(rel, abs) || isRunJson(rel)) out.push(rel);
  }
  out.sort();
  return out;
}

(async () => {
  const aquafier = new Aquafier();
  const creds = loadCredentials();
  const indexRows = [];
  let signer = null;

  for (const rel of targets()) {
    const abs = path.join(REPO, rel);
    const treePath = abs + ".aqua.json";
    const treeRel = rel + ".aqua.json";
    const fileName = path.basename(rel);
    const fileObject = { fileName, fileContent: fs.readFileSync(abs, "utf-8"), path: fileName };

    const gen = await aquafier.createGenesisRevision(fileObject);
    if (isErr(gen)) {
      console.error("genesis failed:", rel);
      (gen.data || []).forEach((e) => console.error(e));
      process.exit(1);
    }

    const wrapper = { aquaTree: gen.data.aquaTree, fileObject, revision: "" };
    const signed = await aquafier.signAquaTree(wrapper, "did", creds, false);
    if (isErr(signed)) {
      console.error("sign failed:", rel);
      (signed.data || []).forEach((e) => console.error(JSON.stringify(e)));
      process.exit(1);
    }

    const tree = signed.data.aquaTree;
    fs.writeFileSync(treePath, JSON.stringify(tree, null, 2) + "\n");

    const hashes = Object.keys(tree.revisions);
    const sigRev = Object.values(tree.revisions).find((r) => r.revision_type === "signature");
    const signerDid = sigRev && (sigRev.signature_public_key || sigRev.signature_wallet_address);
    if (signerDid) signer = signerDid;
    indexRows.push({
      artifact: rel,
      tree: treeRel,
      revisions: hashes.length,
      genesis: hashes[0],
      signer_did: signerDid,
    });
    console.log("aqua:", treeRel, `(${hashes.length} revisions)`);
  }

  const lines = [
    "# AquaTree attestation index - Aqua Protocol v3.2 (aqua-js-sdk)",
    "# Each artifact carries a sidecar <artifact>.aqua.json: genesis (file) + did:key signature revision.",
    "# Local did:key only. Not TSA-witnessed. Not on-chain. Verify with aqua-js-sdk verifyAquaTree.",
    'aqua_protocol_version: "3.2"',
    'sdk: "aqua-js-sdk@3.2.1-45"',
    "sign_type: did_key",
    `signer_did: "${signer || ""}"`,
    `count: ${indexRows.length}`,
    "trees:",
  ];
  for (const r of indexRows) {
    lines.push(`  - artifact: ${r.artifact}`);
    lines.push(`    tree: ${r.tree}`);
    lines.push(`    revisions: ${r.revisions}`);
    lines.push(`    genesis_hash: ${r.genesis}`);
    lines.push(`    signer_did: "${r.signer_did || ""}"`);
  }
  fs.writeFileSync(path.join(REPO, INDEX), lines.join("\n") + "\n");
  console.log(`aqua trees: ${indexRows.length} artifact(s) signed; signer ${signer}`);
})();
