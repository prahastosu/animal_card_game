"""Red-eyed tree frog gripping a stem: vertical pupil, blue flank with cream bars, orange toe pads."""
from _card import save


def foot(x, y, angles, length=20):
    """Orange toes ending in round sticky pads."""
    return "".join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0 H{length}" stroke="#f07c1d" stroke-width="6" stroke-linecap="round"/>'
                   f'<circle cx="{length + 2}" r="6.500" fill="#f7953a"/></g>' for a in angles)


ART = f"""
<path d="M-10 262 C110 236 300 262 460 226" fill="none" stroke="#5f8f3a" stroke-width="22"/>
<path d="M-10 256 C110 230 300 256 460 220" fill="none" stroke="#86b554" stroke-width="7"/>
<path d="M70 250 C40 214 40 170 62 132 C84 168 90 212 78 248Z" fill="#4f8a35"/><path d="M72 248 C62 210 58 172 62 140" fill="none" stroke="#86b554" stroke-width="3"/>
<path d="M252 206 C276 214 292 222 296 236" fill="none" stroke="#3b8d2c" stroke-width="18" stroke-linecap="round"/>
{foot(298, 238, (-24, 6, 40))}
<path d="M116 214 C104 180 128 140 168 118 C200 100 232 88 262 78 C290 66 330 72 346 98 C356 116 350 134 334 142
  C318 150 304 160 292 176 C272 204 232 226 184 232 C150 236 124 232 116 214Z" fill="#53b43a"/>
<path d="M150 230 C190 232 240 222 274 192 C292 174 308 156 334 142 C314 146 292 148 274 158 C236 174 196 186 150 230Z" fill="#fbf3dc"/>
<path d="M168 214 C186 182 222 160 262 154 C256 178 222 206 168 214Z" fill="#2f63c9"/>
<path d="M190 208 L200 180 M210 200 L218 169 M230 190 L236 162 M247 176 L250 157" stroke="#f8e7a0" stroke-width="5" stroke-linecap="round"/>
<path d="M170 122 C200 104 236 92 264 82" fill="none" stroke="#8ad465" stroke-width="7" stroke-linecap="round"/>
<path d="M124 196 C100 208 96 232 118 240 C150 246 190 226 212 208 C222 198 214 186 200 188 C172 192 144 188 124 196Z" fill="#53b43a"/>
<path d="M118 240 C150 246 190 226 212 208" fill="none" stroke="#2f63c9" stroke-width="6" stroke-linecap="round"/>
<path d="M112 230 C132 250 160 252 184 246" fill="none" stroke="#3b8d2c" stroke-width="13" stroke-linecap="round"/>
{foot(186, 246, (-20, 8, 36))}
<path d="M264 166 C262 190 248 204 236 216 C228 226 232 236 242 238" fill="none" stroke="#53b43a" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M258 184 C254 196 246 204 238 212" fill="none" stroke="#2f63c9" stroke-width="5" stroke-linecap="round"/>
{foot(244, 240, (-22, 8, 44))}
<path d="M350 118 C334 126 312 128 292 122" fill="none" stroke="#2f7a23" stroke-width="3" stroke-linecap="round"/>
<circle cx="341" cy="98" r="2.200" fill="#2f7a23"/>
<circle cx="302" cy="84" r="24" fill="#3b8d2c"/><circle cx="304" cy="84" r="19.500" fill="#d8231f"/>
<circle cx="304" cy="84" r="19.500" fill="none" stroke="#8e1210" stroke-width="2.500"/>
<ellipse cx="305" cy="84" rx="4.200" ry="14" fill="#150a0a"/><circle cx="311" cy="76" r="4" fill="#fff"/>
"""
save(__file__, ART)
