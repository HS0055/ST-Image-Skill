# Verify ST-Image

Run `python3 -B -m unittest discover -s tests -v` from the checkout. The tests create temporary destinations and disposable Git repositories. They cover single and full installations, names, references, localization, conflicts, backup behavior and fast-forward updates.

For a manual check, run `python3 scripts/install_skills.py --list --lang hy`. Compare the seven identifiers with the English list. To try the installer without touching your personal skills, use `python3 scripts/install_skills.py --all --destination "$(mktemp -d)/skills"`.

For artwork, check the actual generated files separately. Verify the requested script, spelling, resolution, subject fidelity and crop. Play GIFs and inspect loop seams. Installation tests do not exercise a paid model or verify image quality.
