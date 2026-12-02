# "What can a support worker help with?" (provider account), built with the kit.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../..')
from kit import *
v = Video(D)
# cards, in narration order
v.staged('g1', 'lav', [H(230, 'At home', 150) + tag(150, 560, ICON['pot'], 'Cooking', -3),
                       tag(570, 580, ICON['spray'], 'Cleaning', 2), tag(150, 920, ICON['shower'], 'Showering', 2),
                       tag(570, 900, ICON['shirt'], 'Getting dressed', -2, size=52)])
r = rows(540, [(ICON['bag'], 'Shopping', ''), (ICON['calendar'], 'Appointments', ''), (ICON['group'], 'Community groups', '')], left=110)
v.staged('g2', 'dark', [H(230, 'Out and <span class="l">about</span>', 140, CREAM)] + r)
v.staged('g3', 'beige', [H(200, 'Learn new<br><span class="p">skills</span>', 140) + tag(150, 600, ICON['pot'], 'Cook a meal', -3),
                         tag(570, 620, ICON['bus'], 'Catch the bus', 2),
                         paper(190, 1010, 700, 200, '<div class="s" style="font-size:50px">What&#39;s funded</div><div class="h p" style="font-size:68px">depends on your plan</div>', -1, CREAM)])
v.staged('g4', 'lav', [H(220, 'At H&amp;W,<br><span class="p">ask for a</span>', 140),
                       tag(150, 640, ICON['person_f'], 'Female worker', -3, h=330, size=56),
                       tag(570, 660, ICON['person_m'], 'Male worker', 2, h=330, size=56)])
g = greetings()
v.staged('g5', 'beige', [H(230, 'We <span class="p">speak:</span>', 150) + g[0]] + g[1:] + [phone(), sticker(1250, 'Reply in 2 business hours')])
v.staged('end', None, end_note('Help at home.', 'Help out and about.', 'Share it with someone who needs it.'))
v.captions(json.load(open(D + '/words.json')), fix={'two': '2'})
if 'cards' in sys.argv: v.render(); sys.exit()
v.render()
seg = [('anim', 'a1.mp4', 0, 2.45, None), ('anim', 'a2.mp4', 2.45, 5.45, None),
       ('card', 'g1', 5.45, 9.3, [5.45, 6.28, 7.06, 8.0]), ('card', 'g2', 9.3, 13.9, [9.3, 10.76, 11.5, 12.42]),
       ('anim', 'a3.mp4', 13.9, 16.0, None), ('card', 'g3', 16.0, 21.1, [16.0, 17.28, 18.92]),
       ('card', 'g4', 21.1, 24.9, [21.1, 23.14, 23.96]),
       ('card', 'g5', 24.9, 37.9, [24.9, 26.3, 26.76, 27.6, 28.26, 29.3, 35.16]),
       ('end', 'a4.mp4', 37.9, 41.2, [37.95, 38.5, 39.1, 39.7])]
print('done', compose(v, seg, D + '/support-worker.mp4', KIT + '/music-bed.mp3', end=41.2, cover=os.environ.get('COVER')))
