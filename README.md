# Repository that allows TAMU SRT Valor teams to track changes across their rocket simulations

Design files for teams Valor 1–9, with a website that tracks how each rocket changes over time. This repository is an adapted copy of the general team repository, [tamusrt/dynamics](https://github.com/tamusrt/dynamics), set up for the Valor competition. It is maintained separately, so changes in either repository do not carry over to the other.

## The website

Open the latest **Flight history site** run under the **Actions** tab to find the link.

- **History, Flight plots, Changelog:** OpenRocket results and design changes
- **Vehicles:** rocket geometry (always shows every team)
- **RASAero:** apogee, max speed and time to apogee. Click a commit ID to see that version of the file.

Use the team menu at the top to show one team. A link ending in `?team=Valor_3` opens that team directly.

## Set up your team

You need Git, Python 3.9+ and write access to this repository. This downloads only your team's folder and the shared tools (change `Valor_3` to your team):

```
git clone --filter=blob:none --sparse <repository-url>
cd <repository-folder>
git sparse-checkout set tools aero_modeling/Valor_3
```

## Add your files

Put these in `aero_modeling/Valor_N/`:

- one OpenRocket file (`.ork`)
- one RASAero II file (`.CDX1`)
- any custom motor files (`.eng` or `.rse`)

## Daily use

1. Run `git pull` before you open your design.
2. Run `python sync.py` and leave it open (use `python3` or `py` if needed).
3. Edit your rocket. In RASAero, **run the simulation before saving**, or the site may show old numbers.
4. Each save is committed and pushed, and the site rebuilds in a few minutes.

To sync by hand instead:

```
git add aero_modeling/Valor_3
git commit -m "Describe your change"
git pull --rebase
git push
```

## Rules

- Edit only your own team's folder.
- Do not edit the same design on two computers at once. Rocket files do not merge well.
- **Nothing here is private between teams.** Anyone with access can view every folder, and the team menu is only a filter.

## Troubleshooting

| Problem | What to try |
|---|---|
| Run stuck on “Waiting for a runner” | Check [githubstatus.com](https://www.githubstatus.com) |
| Build has a red X | Open the run and read the failed step |
| RASAero numbers look old | Rerun the simulation, save and sync |
| Push rejected | Run `git pull --rebase`, then `git push` |
