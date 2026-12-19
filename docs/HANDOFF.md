# How to move this design into the real app

1. Create a Next.js project (`npx create-next-app@latest taste-of-mom`, TypeScript, App Router, no Tailwind) or use an existing one.
2. Unzip this bundle into the project root, next to package.json. Files: CLAUDE.md, PROJECT_STATUS.md, PROMPTS.md, design/, public/, skills/.
3. Install the skill: save `taste-of-mom-design` from the card in the Claude chat, or copy skills/taste-of-mom-design/SKILL.md to .claude/skills/taste-of-mom-design/SKILL.md in the project.
4. Screenshot each approved canvas board and save into design/reference/ (homepage.png, mobile-1.png, mobile-2.png, mobile-3.png).
5. Open Claude Code in the project root and follow PROMPTS.md from step 1.
