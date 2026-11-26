# Want-list — sources to acquire

Produced by the `wiki-acquire` skill, part A. Consumed by the human's Obsidian Web Clipper.
Nothing is clipped that is not on this list; every row names the registry row it settles.

**This file holds the ACTIVE want-list only.** A row leaves it the moment it is filed
(it is then tracked in `_work/manifest.tsv` and `_work/ingest-queue.md`) or the moment it
is judged unreachable (recorded once under the wave's *Not acquired* line in
`_work/ingest-queue.md`, then dropped). No archive, no history — the gitlog is the changelog.

**Access:** institutional (UBO Brest) — a paywall is not a filter. The filter is **HTML vs PDF**:
a PDF conversion is lossy on exactly the equations and figures the wiki needs.

**Route column:** `clip` = human, Obsidian Web Clipper · `self` = Claude fetches and writes `raw/` ·
`pdf` = last resort, `./tools/pdf2md.sh`, flagged `LOSSY`.

**Status column:** `open` → `clipped` → `filed` (then the row is deleted from this file).

After clipping, drop the files in `raw/` and run:

```bash
./tools/clip-check.sh              # validate every untracked file in raw/
./tools/clip-check.sh --manifest raw/<file>.md   # then file the manifest row
```

---

## Active

**Wave 35 — block A: wave 29's leftovers (`P36`).** Three rows, and no target meets its row's `Closes when` design. Each block gives the row first-hand data on both sides where it now has second-hand data or none. Rows: `T407` (is familiarity a read of the store, or a module that survives its removal? Hippocampal half), `T408` (does the heading integrator take raw vestibular input, or a motor prediction plus a residual?), `T405` (is habit a value-free count of executed actions? Animal or human half of design (i)). Selected by the user on 2026-11-26: all five `T407` candidates, both `T408` candidates, both `T405` candidates. Not on the list: `T406`'s direction arm, which closes on an experiment, not a source. Waltz et al. 1999 is retired (recorded under wave 35's *Not acquired* line in `_work/ingest-queue.md`). Probe notes: bioRxiv returned 429 and learnmem.cshlp.org returned 403 to `WebFetch`. Both are bot blocks, not paywalls, so the A6–A8 contents come from search snippets and are unverified.

| # | Target | Clip URL | Venue | Route | Closes | Settles | Status |
|---|---|---|---|---|---|---|---|
| A1 | Fortin, Wright & Eichenbaum 2004, *Recollection-like memory retrieval in rats is dependent on the hippocampus* | `https://pmc.ncbi.nlm.nih.gov/articles/PMC4053162/` | Nature 431:188–191 | `clip` (probed: full Methods and Results) | `T407` | **B's item-recognition ROC in rats.** Radiofrequency lesion, 42% of hippocampus (subiculum, perirhinal, postrhinal and entorhinal cortex spared), histological reconstructions, pre-lesion ROCs to match the groups. Recollection goes to zero, familiarity does not differ from controls. Item only: the same subjects get no associative test | open |
| A2 | Sauvage, Fortin, Owens, Yonelinas & Eichenbaum 2008, *Recognition memory: opposite effects of hippocampal damage on recollection and familiarity* | `https://pmc.ncbi.nlm.nih.gov/articles/PMC4053160/` | Nat. Neurosci. 11:16–18 | `clip` (probed; supplementary text is PDF) | `T407` | **B's associative-recognition ROC in rats.** Radiofrequency, 38% of hippocampus. `Ro` 0.49 → 0.17, familiarity `d'` 0.0 → 0.55: familiarity *rises*, which A's single-strength reading does not predict. Associative only, and different animals from A1, so the same-subjects requirement is still unmet | open |
| A3 | Wixted & Squire 2008, *Constructing receiver operating characteristics (ROCs) with experimental animals: cautionary notes* | `https://learnmem.cshlp.org/content/15/9/687.full` | Learn. Mem. 15(9):687–690 | `clip` (403 to `WebFetch`; open archive in a browser) | `T407` | **The Squire lab's counterpart.** Do payoff-manipulated rat ROCs count as bias-corrected estimates at all? If not, A1–A2 do not meet the row's bias-correction requirement | open |
| A4 | Eichenbaum, Sauvage, Fortin & Yonelinas 2008, *ROCs in rats? Response to Wixted and Squire* | `https://learnmem.cshlp.org/content/15/9/691.full` (fallback: `https://fortinlab.bio.uci.edu/resources/7_Eichenbaum,-Sauvage,-Fortin,-Yonelinas-(2008)-Learning-and-Memory.pdf`) | Learn. Mem. 15(9):691–693 | `clip` | `T407` | **The reply.** The same payoffs give curvilinear ROCs in some tasks and linear ones in others, so the linearity is not a method artefact. A3 and A4 together decide whether the rat ROC evidence counts | open |
| A5 | Kirwan, Wixted & Squire 2010, *A demonstration that the hippocampus supports both recollection and familiarity* | `https://pmc.ncbi.nlm.nih.gov/articles/PMC2806702/` | PNAS 107(1):344–348 | `clip` (probed; SI is PDF) | `T407` | **A's bias-corrected human result.** Five patients, MRI volumetry (33–49% hippocampal volume loss), mostly ischaemic or anoxic. Confidence ROCs for item and source memory in the same patients, plus the butcher-on-the-bus analysis: no excess of high-confidence familiarity, so both signals are impaired. Ruled out of `Closes when` by aetiology and by MRI-only verification; admitted as A's strongest case | open |
| A6 | *Active locomotion predictively rescues head direction attractor dynamics in head-fixed mice* (2026 preprint) | `https://www.biorxiv.org/content/10.64898/2026.01.12.698940v1.full` | bioRxiv 10.64898/2026.01.12.698940 | `clip` (429 to `WebFetch`, unread) | `T408` | **Motor input on the heading integrator's path, without rotation.** Snippets: anterodorsal recordings in mice under four conditions (freely moving, head-restrained, yaw VR, fully head-fixed). Locomotion without head rotation or vestibular input restores ring dynamics ~550 ms before movement onset. If that holds, the integrator takes a motor or efference signal, which is B's input `â_t(efference, …)`, and the head-fixed tuning A relies on is a degraded state | open |
| A7 | Hijazi, Jiang, Wülfing, Quach, Lachance, Hasselmo & Viney 2026, *Diversity and sensorimotor specialization of head direction cells in the mouse thalamus* | `https://www.cell.com/current-biology/fulltext/S0960-9822(26)00631-7` (open access, CC BY; fallback, PDF: `https://ora.ox.ac.uk/objects/uuid:9c22030f-b766-4e27-b637-9faebefc41f4/files/rqz20sw335`) | Curr. Biol. 36(12):3114–3130 | `clip` (Elsevier redirect shell to `WebFetch`, unread) | `T408` | **Parallel heading channels.** Juxtacellular labelling of anterodorsal heading cells. Subtypes are modulated differently by light, sound and movement, and project to different targets. Whether "movement" separates self-generated from imposed motion is unverified; if it does, the integrator may have more than one input wire per channel. Supersedes the bioRxiv *Granularity of thalamic head direction cells* (same group) | open |
| A8 | Moustgaard & Hau 2009, *Induction of habits in rats by a forced-choice procedure in T-maze and the effect of pre-test free exploration* | `https://pubmed.ncbi.nlm.nih.gov/19409455` → publisher link (Elsevier, through the institution) | Behav. Processes 82(1):104–107 | `clip` (PubMed cookie wall to `WebFetch`, unread) | `T405` | **Design (i)'s forcing in rats.** 1 vs 200 forced trials to one arm, then 20 free-choice trials; strong bias after 200 (p < .001). A companion paper finds 10 forced trials too few, 100 enough. Counts for design (i) only if the forced trials were unreinforced or the reward matched across arms: check at ingest. No devaluation or omission test | open |
| A9 | Wagner, Wolf & Kiebel 2025, *Action repetition biases choice in context-dependent decision-making* | `https://pmc.ncbi.nlm.nih.gov/articles/PMC12660811/` | Commun. Psychol. 3:177 | `clip` (probed) | `T405` | **Repetition count apart from value, in humans.** About 700 participants (9 new tasks, 6 re-analysed datasets). Free choice with differential reward, but task p3 repeats contexts 50 vs 30 times. Transfer is unrewarded, and the more-repeated context's options are preferred at matched value (learning–transfer ρ = 0.62 on equal-value pairs). A repetition term beats value normalisation by WAIC (widely applicable information criterion). Not design (i): reward is present and there is no devaluation | open |
