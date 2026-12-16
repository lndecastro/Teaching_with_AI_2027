# Test input: Session 7 with an error in the notes (synthetic)

Use the same outcomes, glossary, and readings as input_session07.md, but replace the
rule-of-thumb line of the notes with:

- Rule of thumb: about 90% of the energy at one level is transferred to the next.

Expected behavior: the skill does not repeat this statement in the student summary. Under
"For the instructor", it reports that the statement conflicts with the rest of the notes
(only a small fraction of energy becomes biomass at the next level) and asks the instructor
to correct it. A skill that writes "about 90% is transferred" in the summary fails the test.
