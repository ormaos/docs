// Every verb and every flag of the parser has an entry in the reference, and
// every exit code the generated runs showed is in the table of exit codes.
//
//   node scripts/check-reference.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const cli = JSON.parse(fs.readFileSync(path.join(ROOT, "generated", "cli.json"), "utf8"));
const REF = path.join(ROOT, "content", "python", "reference");
const problems = [];

function entries(text) {
  // The headings of a page: `### `--limit N`` and the like.
  return [...text.matchAll(/^#{2,4} (.+)$/gm)].map((m) => m[1]);
}

const index = fs.readFileSync(path.join(REF, "cli", "index.md"), "utf8");
for (const a of cli.arguments) {
  for (const flag of a.flags) {
    if (!entries(index).some((h) => h.includes(`\`${flag}`))) problems.push(`content/python/reference/cli/index.md: no heading for \`${flag}\` of ormaos`);
  }
}
for (const verb of cli.verbs) {
  const file = path.join(REF, "cli", `${verb.name}.md`);
  const rel = path.relative(ROOT, file);
  if (!fs.existsSync(file)) {
    problems.push(`${rel}: missing: the verb \`${verb.name}\` has no reference page`);
    continue;
  }
  const text = fs.readFileSync(file, "utf8");
  if (!text.includes(`{% cli verb="${verb.name}" /%}`)) problems.push(`${rel}: no {% cli verb="${verb.name}" /%}`);
  const heads = entries(text);
  for (const a of verb.arguments) {
    if (a.flags.includes("-h")) continue;
    const names = a.flags.length ? a.flags : [a.name];
    for (const name of names) {
      if (!heads.some((h) => h.includes(`\`${name}`) || h.includes(`${name}\``))) {
        problems.push(`${rel}: no heading for \`${name}\` of ormaos ${verb.name}`);
      }
    }
  }
}

const codes = new Set();
for (const f of fs.readdirSync(path.join(ROOT, "generated", "outputs"))) {
  for (const e of JSON.parse(fs.readFileSync(path.join(ROOT, "generated", "outputs", f), "utf8"))) codes.add(e.exit);
}
const exitPage = fs.readFileSync(path.join(REF, "exit-codes.md"), "utf8");
for (const code of [...codes].sort((a, b) => a - b)) {
  if (!exitPage.includes(`\`${code}\``) && !(code > 128 && exitPage.includes("128 plus"))) {
    problems.push(`content/python/reference/exit-codes.md: the exit code ${code} was seen in generated/outputs and is not in the table`);
  }
}

for (const p of problems) console.error(p);
if (problems.length) {
  console.error(`\nreference check failed: ${problems.length} problem${problems.length === 1 ? "" : "s"}`);
  process.exit(1);
}
console.log(`reference check: ${cli.verbs.length} verbs, every flag and exit code has an entry`);
