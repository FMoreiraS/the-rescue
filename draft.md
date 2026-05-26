# The Fortress
## Purpose
The Fortress is a game demo made to practice my skills on Python, design patterns,
and programming logic. The purpose is very simple: to develop a 2D game, using
any library or API.

## Concept
I thought in a top-down action RPG game, similar to ChillyRoom's Soul Knight,
that I played when I was a teenager. Since the game do not need to be very
complex (it is supposed to be like a demo) it may consist in only one level,
but with a play time around 10 minutes.

### The story
This is the initial draft. A young hunter named Leon lives in a small medieval
village, and he just had being married on very beautiful woman, Lily.
Even before the beginning of the "honeymoon", a wicked lord, called Zyron,
seen Lily in the village and, enchanted by her beauty, took her to his
big fortress, some miles far there.  
Leon, after being informed about this, became wrathful. He, with a breastplate,
a shield, and a sword, gone to the evil lord's fortress to rescue his beloved wife.
This way begins Leon's adventure. He invaded secretly the fortress, but soon
gets noted by the evil lord's soldiers and a fierce battle begins. Leon passed
through some roofs, defeating dozens of soldiers, then finds Zyron at the top
of the fortress. They battled brutally, and Leon won. Finally, Leon was able to
rescue Lily, that was chained in a dark room, and then they returned home.

> Short pixel art animations, before and after the gameplay, would be good to
> give more immersion in the story.

## Gameplay
### Controls
I thought to move the character with:
- w (up)
- a (left)
- d (right)
- s (down)

and use the mouse to make attacks (left click) and to defend (right click),
and the direction of attacks and defenses may follow the mouse movement. If this
use of the mouse make the development too much hard, I may reconsider.

### Win and lose conditions
Initially, I do not know if it would be good to set a timeout as an additional
losing condition, it could make the game more difficult, but fits well in the
story. The win condition, naturally, is to defeat all the enemy soldiers and
Zyron. I would like to give just a few HPs to the player, to make the gameplay
more realistic and to force the player to use wisely the shield. But it would
not be bad to add some healing items in the game.

### Enemies
Since the enemies should move as real people would, I do not know how might I
define their movements.