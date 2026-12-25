# Koi pond: design (approved in chat)

**Why:** a toy for a young child who cannot read yet. The koi she made herself are the reason to come back.

**Approaches:** presets only (simple, less personal); random button only (fast, not hers); preset + finger painting (picked).

- **Pond:** seen from above. Tap drops food (pellets, lettuce, watermelon); koi race, eat and grow. They never starve or die.
- **Koi maker:** 12 real patterns, tap a pattern again for a new arrangement, body and spot colours, finger paint, 3 fin shapes, surprise, undo.
- **Babies:** every new koi starts as a baby. A surprise baby is born plain and shows its random pattern once it has eaten enough.
- **Net:** its own tool, so a tap on the water still means feed. A caught koi goes in a tub: sell it (two taps, 1 to 10 coins by size, cannot be undone) or put it back. Coins only add up for now.
- **Editing** starts from the My koi list, never from a tap on the water, because that tap means "feed".
- **Saving:** localStorage only, validated on load. Up to 20 koi.
- **Form:** one HTML file on the child-game template, `koi/index.html`. Full screen: the pond fills the display, buttons float on it, and lists open in a sheet. Sound with mute; eating sounds like water, not crunching. Also packed as an Android app.
- **Not in it:** a shop, breeding, hunger, multiplayer, sync between devices.
- **Failure would be:** needing to read, losing a painted koi, or under 45 fps on a phone-sized screen with 20 koi.
