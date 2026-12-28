# Release checklist

Target: r3con-ng/AI-Engineer-OS
Version: v1.0.0 (proposed)
Visibility: public only after owner approval
Description: A portable, adaptive AI engineering mentor with project-based learning, assessments and personalized roadmaps.
Topics: ai-engineering, agent-skills, llm, rag, mcp, education, roadmap
Tagline: Learn. Build. Prove.

## Release gates
- [ ] Validate source package and tests locally; retain evidence.
- [ ] Repeat behavioral cases on at least one fresh chat, and preferably Claude and Gemini before claiming cross-platform behavioral verification.
- [ ] Review attribution, licensing, privacy and docs; remove any personal state.
- [ ] Obtain explicit owner approval for GitHub creation/publication and visibility.
- [ ] Confirm repository ownership and whether target already exists. Never overwrite an unrelated repository.
- [ ] Initialize/upload repository after approval; verify remote contents and default branch.
- [ ] Confirm GitHub Actions passes on the exact commit. Do not claim hosted CI from local execution.
- [ ] Create v1.0.0 tag/release only after owner approval; attach skill.zip and optionally complete source archive.
- [ ] Set description/topics and preview social branding before publication.
- [ ] Ask before adding project to portfolio or profile README.

## Branding
Use the included [banner](../assets/banner.svg) as the README header. Palette: navy #0b1424, teal #53e0c3, off-white #f3f7fb. The original AI monogram and concise tagline should be used consistently. For GitHub social preview, export to an accepted raster format if required by GitHub's current settings; no preview has been uploaded.

## Proposed release notes
AI Engineer OS 1.0.0 introduces a portable mentor for applied AI engineering. Start with a questionnaire and diagnostic, approve a personalized roadmap, build evidence through three production-oriented projects, and transfer your progress across assistants. Optional integrations require supported tools and consent.

Download the universal master prompt or skill archive. See INSTALL.md for platform instructions.

No model APIs, paid dependencies or service credentials are needed for the instruction package. Local tests cover deterministic calculations and packaging; AI behavior depends on model and tools. See the smoke case suite for live verification.
