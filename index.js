import { fileURLToPath } from "node:url";
import { apply as applyFilesystemProvider } from "@deepseek-ai/dsh-skill-filesystem";

// The skill directory shipped inside this package. DSH loads it the same way as
// a skill under `$DSH_HOME/skills`, so nothing has to be copied by hand.
const skillsRoot = fileURLToPath(new URL("./skills/", import.meta.url));

export const name = "autonomous-dev-security-auditor-skills";
export const inject = ["skills"];

export function apply(ctx) {
  applyFilesystemProvider(ctx, {
    providerName: name,
    includeDefaultRoots: false,
    bundledSkillDir: skillsRoot,
    watch: false,
  });
}
