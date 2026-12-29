"""Card text and movement for every power: name | movement | description."""

RAW = """
Fire|burst|Create and command flame and heat, from a single spark to a wall of fire. The user can aim it, feed it or smother it.
Cold|build|Drain heat until things freeze solid. The user can frost a surface, stop a flow or chill a whole room.
Water|ripple|Move water as liquid or vapour. The user can shape waves, gather mist and pull moisture from the air.
Air|breathe|Command wind and gases. The user can stir a breeze, raise a gale or take the air away.
Earth|build|Shape rock and every grain of it, from boulders to dust. The ground moves as the user wishes.
Metal|beat|Bend and move any metal. Blades, locks and armour answer the user as if they were soft.
Plants|build|Make plants grow and obey. Roots bind, vines climb and bare wood blooms.
Fungi|build|Grow mushrooms, mould and spores almost anywhere. Quiet, patient and hard to stop.
Fibre|flash|Spin and steer thread of any kind. The user can weave webs, tie bonds or unravel cloth.
Ink and paint|ripple|Command pigment as a living substance. Lines move, colours spread and pictures leave the page.
Oil and wax|breathe|Control oils, tar, fats and waxes. The user can make things slick, sticky, sealed or ready to burn.
Plastic and rubber|breathe|Reshape synthetic materials. Everyday objects can stretch, melt or harden on command.
Food|beat|Create and change food and drink. A crumb becomes a feast, and water becomes something sweeter.
Acid|fade|Make and steer corrosives. What the user touches with them slowly eats away.
Scent|ripple|Create, change or remove smells. A scent can lure, warn, calm or hide a trail.

Lightning|flash|Create and direct electricity. The user can strike, power or short out what stands nearby.
Magnetism|pull|Control magnetic fields and everything they grip. Metal can be drawn close or flung away.
Light|burst|Create and bend light. The user can blind, illuminate, cut or paint images in the air.
Darkness|pull|Shape shadow into something solid or smothering. Where it gathers, nothing can be seen.
Vibration|ripple|Command sound and shockwaves. A whisper, a scream or an earthquake all come from the same gift.
Gravity|pull|Change how hard the world pulls. The user can pin things to the ground, make them drift, or gather them toward one point.
Radiation|burst|Give off and control nuclear radiation. An unseen power that is as dangerous as it is strong.
Kinetic control|shake|Add, stop or redirect motion. A falling rock can halt, and a thrown blade can turn back.
Friction|shake|Decide what slips and what grips. A floor turns to ice, or a sliding thing stops dead.
Explosion|burst|Make things detonate. The user chooses what bursts, how hard and when.
Telekinesis|breathe|Move objects with the mind alone. No touch and no tool is needed.
Force field|beat|Turn energy into something solid. Walls, shields and shapes appear and hold.

Super strength|beat|Lift, throw and strike far beyond human limits. Doors, walls and vehicles give way.
Super speed|shake|Move and react in a blink. To the user the world seems almost still.
Invulnerability|beat|Take blows that would break anyone else. Harm simply fails to land.
Stamina|beat|Never tire. The user can run, fight or work long after others have dropped.
Agility|shake|Balance and dodge with perfect control. Narrow ledges and flying blows are no trouble.
Regeneration|build|Regrow what is lost. Wounds close and limbs return.
Immortality|breathe|Never grow old. Years pass and leave the user unchanged.
Self-sustenance|breathe|Need no food, sleep or air. The body keeps itself going.
Environmental adaptation|breathe|Live unharmed where others cannot: the deep sea, open space or burning desert.
Reactive adaptation|shake|The body answers each threat with a new defence. What hurt once rarely works twice.
Adhesion|pull|Cling to any surface. Walls and ceilings become floors.
Matter eating|pull|Chew and digest anything at all, whether stone, steel or stranger things.
Conditional empowerment|build|Grow stronger when a trigger is met, such as rage, pain, moonlight or victory.

Shapeshifting|breathe|Become a copy of someone or something else and gain what that form can naturally do. Made for disguise and stealth.
Elasticity|shake|Stretch, squash and spring back like rubber. Reach and bounce have few limits.
Size change|breathe|Grow to tower over buildings or shrink to slip through a keyhole.
Body substance change|flash|Turn your own body into another material, such as stone, metal or flame.
Density control|pull|Become heavy and hard as iron, or light enough to drift.
Intangibility|fade|Pass through solid things. Walls and blows go straight past.
Invisibility|fade|Vanish from sight. Others look right through the user.
Duplication|build|Split into several complete selves, each able to think and act.
Body splitting|burst|Come apart on purpose and control every piece, then join up again.
Fusion|pull|Merge two or more beings into one with the gifts of each.
Extra body parts|build|Grow parts your body never had, such as eyes, arms, wings or a tail, and use them as your own.
Symbiotic bonding|beat|Host a living partner and share in its strength.

Healing|build|Restore the health of others. Cuts close and sickness lifts.
Resurrection|burst|Bring the dead truly back to life, even the user's own self.
Life-force control|ripple|Use, give or drain the energy that keeps things alive.
Age change|breathe|Make living things older or younger. Seedlings tower and elders turn young.
Disease|burst|Create and command illness. It can spread it, stop it or take it away.
Poison|ripple|Make and control toxins, from a sleepy haze to deadly venom.
Blood|beat|Command blood. The user can stop a wound, or turn it into a tool.
Bone|build|Grow and shape bone into blades, armour or new support.
Nerve control|flash|Switch feeling on and off. Pain, numbness and lost senses follow.
Fertility|breathe|Raise or remove the power to bring new life, in people, animals or fields.
Evolution|build|Push a living thing forward or backward along the path of its kind.
Life creation|burst|Make new living creatures that never existed before.
Animal control|ripple|Speak to animals and have them answer the call.

Telepathy|ripple|Read and send thoughts without a word. The user can link minds together and close their own against intruders.
Mind control|pull|Override another's will. Their actions follow the user's wishes.
Memory change|flash|Erase, rewrite or plant memories. The past a person knows can be changed.
Emotion control|beat|Sense and shift feelings, from fear and fury to calm and affection.
Illusion|flash|Make others see, hear or feel what is not there.
Dream control|breathe|Step into dreams and shape them from within.
Sleep|breathe|Send others to sleep, or wake them, at will.
Mind breaking|shake|Shatter a mind's defences and leave it in pieces.
Personality change|flash|Rewrite who someone is, including their habits and values.
Intellect change|build|Make others sharper or slower of thought.
Imperceptibility|fade|Slip out of notice. People forget the user was ever there.

Super senses|burst|See, hear and feel far beyond normal, even through walls or in the dark.
Precognition|ripple|Catch sight of what has not happened yet.
Postcognition|pull|Read the past from a place or an object.
Clairvoyance|ripple|See places far away without leaving your seat.
Supernatural sensing|ripple|Notice hidden powers, magic, life and spirits.
Finding|pull|Always know where to look for what you seek.
Truth sense|shake|Know whether anything said or written is true, even when its author believes it. It only judges what its author meant as fact, never a guess made for you to check.
Appraisal|flash|Look at anything and know what it is, what it is worth and where it is weak.
Omnilingualism|ripple|Understand every language, spoken or written.
Super intelligence|flash|Think far beyond human limits, and solve what others cannot.
Perfect memory|build|Remember everything, exactly, forever.
Instant learning|build|Master a skill after seeing it once.
Combat mastery|shake|Handle any weapon, or none, with uncanny skill.

Flight|burst|Fly under your own power, with or without wings.
Teleportation|flash|Jump from one place to another in an instant.
Dimension travel|pull|Cross into other worlds and universes.
Pocket dimension|breathe|Keep a private space that only you can open, for storage or shelter.
Omnipresence|burst|Be in many places, or all of them, at once.
Time control|ripple|Slow, stop, rewind or travel through time.

Conjuration|burst|Call objects out of nothing.
Transmutation|flash|Turn one substance into another, such as lead into gold.
Erasure|fade|Remove things from existence, leaving nothing behind.
Decay|fade|Make things rot, rust and crumble.
Repair|pull|Make broken things whole again.
Animation|shake|Give objects movement and make them obey.
Technopathy|flash|Speak to machines and data with the mind.
Hardness change|beat|Turn steel soft as clay, or paper hard as stone.
Structure control|shake|Move walls, floors and rooms like pieces of a puzzle.
Enchanting|ripple|Store a lasting power inside an object.
Picture crossing|breathe|Step into images, books and screens, or pull things out of them.
Mirror control|flash|Use reflections as doors, traps or copies.

Soul control|pull|Take, hold, change or wound a soul.
Necromancy|build|Raise the dead and command them.
Mediumship|ripple|Speak with those who have died.
Astral projection|burst|Send your spirit out to travel while your body stays behind.
Possession|pull|Enter another body and take the controls.
Reincarnation|build|Be born again and keep the skills of past lives.
Summoning|pull|Call beings to your side to serve or protect.
Sealing|pull|Lock a being or a force away where it cannot act.
Curses|shake|Lay lasting misfortune on a target until it is lifted.
Purification|burst|Cleanse corruption, curses and evil.

Power copying|flash|Use a power after seeing it in action.
Power theft|pull|Take someone's power away and keep it.
Power nullification|fade|Switch powers off, and shrug off their effects.
Power granting|burst|Give powers to others, or wake the ones they carry.
Power scaling|breathe|Make another's power stronger or weaker.
Energy absorption|pull|Soak up incoming attacks and put that energy to use.
Reflection|shake|Send an attack straight back where it came from.

Luck and fate|flash|Tilt the odds, so that chance falls your way or against a rival.
Causality|ripple|Break or reorder cause and effect.
Contracts|beat|Make agreements that cannot be broken.
Word power|ripple|What the user says or writes comes true.
Rule imposition|beat|Mark out a space where your rules decide what happens.
Linking|beat|Tie targets together, so that what happens to one happens to all.
Intangible trade|flash|Take or swap things you cannot hold, such as a name, a voice or a talent.
Inversion|shake|Flip a thing into its opposite.
Quantity change|build|Raise or lower how many there are of something.
Severing|burst|Cut anything at all, even a bond or a promise.
Opening and locking|breathe|Open or close anything, with or without a lock.
Fourth-wall awareness|flash|Know that you are in a story, and use that knowledge.

Reality warping|shake|Change anything at will. What the user imagines becomes real.
Omniscience|burst|Know everything there is to know.
Matter manipulation|build|Control all matter, down to its smallest parts.
Energy manipulation|ripple|Control energy in every form.
Biological manipulation|beat|Reshape any living tissue.
Space manipulation|breathe|Bend, fold and stretch space itself.
Psionics|ripple|Hold the full range of mental powers.
Magic|flash|Cast spells that can do nearly anything.
Concept manipulation|breathe|Command ideas themselves, such as love, order or luck.
Power creation|burst|Invent new powers whenever they are needed.
"""

CARDS = {name: (move, text) for name, move, text in (line.split("|") for line in RAW.strip().split("\n") if line)}
