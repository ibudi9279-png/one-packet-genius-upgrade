# Build log — One Packet, One Genius Upgrade

Gate (from kit competition.yaml): `/output/entry.txt` is UTF-8 text of 1 to
180 characters, not only white space. Judge: chef/food writer, deliciousness
first, then practicality for a home cook, then vivid sensory detail; one
sentence, real ingredient or simple technique, clear English, no wasted words.

Field read: thousands of entries, titles saturated with chili crisp,
yolk-plus-Kewpie tonkotsu emulsion, miso brown butter, jammy egg, peanut
satay. Lesson applied: do not discard the familiar premise — write its best
version; one exact mechanism plus an identity/money consequence; literal
human title, no technical parameters in the title; use the full byte budget.

Candidates drafted (~10):
1. Chili crisp spoonful, fiery/crunchy/glossy — first thought, field's most common, discarded.
2. Yolk + Kewpie mayo tonkotsu soup — generic version of the saturated premise.
3. Pea-sized shrimp paste fried brick-red, beach-grill fragrant — vivid but polarizing, less practical pantry-wise.
4. Kecap manis caramelized in a smoking pan, mahogany mie goreng glaze — strong runner-up.
5. American cheese slice melted orange and clingy — cheap, but flat.
6. Lacy crackling fried egg, jammy yolk as sauce — good texture, weaker transformation.
7. Tahini whisked with noodle water and lemon — creamy, less restaurant-like.
8. Kimchi-juice brown butter — nutty/tangy, two-step and niche.
9. Noodles cooked in milk — chowder-rich, one note.
10. Seasoning packet sizzled in scallion oil with black vinegar — fragrant, less delicious-sounding.

Chosen: temper one yolk with exactly three spoonfuls of hot broth until it
ribbons, toss off the heat, watery soup turns glossy, golden and lip-coating,
closing on the money consequence "an $18 ramen-shop bowl for coins".
179 of 180 characters, one sentence.

Title: "An $18 Ramen-Shop Bowl for Coins" — literal human title naming the
consequence, not the technique parameters.

Tests: two local runs to separate output dirs, byte-identical, gate length
and single-sentence checks pass; negative test confirms the guard rejects
blank, multi-line, over-length and multi-sentence text.
