# Batch 2 provider videos: cards, scene timing (by spoken phrase), end notes, covers and post captions.
from kit import *

def note(y, small, big, col=CREAM, x=150, w=780, h=230, rot=-1):
    return paper(x, y, w, h, f'<div class="s" style="font-size:50px">{small}</div><div class="h p" style="font-size:70px;text-align:center">{big}</div>', rot, col)
def big(y, txt, size=150, color=DARK): return H(y, txt, size, color)
TAGS2 = [(150, 600, -3), (570, 620, 2)]
TAGS3 = [(150, 560, -3), (570, 580, 2), (360, 900, -1)]
SHARE = 'Share it with someone who needs it.'
TAGS_IG = '#NDIS #NDISAustralia #NowYouKnow #LoganQLD #BrisbaneNDIS'
QS = 'Questions? Call The Health & Well-being Hub on 0433 604 507. We reply within 2 business hours.'

def v01(v, T):
    v.staged('g1', 'lav', [big(250, 'Usually,<br><span class="p">no.</span>', 180), note(800, 'The NDIS doesn&#39;t normally pay', 'family for care')])
    v.staged('g2', 'dark', [big(230, 'Special <span class="l">cases?</span>', 140, CREAM)] + rows(600, [(ICON['talk'], 'The NDIA may agree', ''), (ICON['handset'], 'Ask them first', 'before you pay anyone')], left=110))
    v.staged('g3', 'lav', [big(220, 'At H&amp;W,<br><span class="p">ask for a</span>', 140), tag(150, 640, ICON['person_f'], 'Female worker', -3, h=330, size=56), tag(570, 660, ICON['person_m'], 'Male worker', 2, h=330, size=56)])
    g = greetings()
    v.staged('g4', 'beige', [big(230, 'We <span class="p">speak:</span>') + g[0]] + g[1:])
    v.staged('end', None, end_note('A break for family.', 'Support for you.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('usually no'), [T('usually no'), T('the ndis doesnt')]), ('anim', 2, T('it sees that')),
            ('card', 'g2', T('in some special'), [T('in some special'), T('the ndia may'), T('ask them first')]), ('anim', 3, T('what the ndis can pay')),
            ('card', 'g3', T('at h'), [T('at h'), T('female'), T('male')]),
            ('card', 'g4', T('we speak'), [T('we speak'), T('arabic'), T('somali'), T('dari'), T('and amharic')]), ('end', 4, T('save this'))]

def v02(v, T):
    v.staged('g1', 'lav', [big(260, 'It <span class="p">can.</span>', 190), note(760, 'If public transport is hard', 'because of your disability')])
    v.staged('g2', 'dark', [big(200, 'Getting to', 130, CREAM)] + rows(430, [(ICON['briefcase'], 'Work', ''), (ICON['book'], 'Study', ''), (ICON['heart'], 'Therapy', ''), (ICON['group'], 'Community', '')], left=250, gap=230))
    v.staged('g3', 'beige', [big(230, 'Not <span class="p">covered:</span>'), note(600, 'The everyday travel costs', 'everyone has', LAV)])
    v.staged('end', None, end_note('Getting there matters.', 'Check your plan.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('it can'), [T('it can'), T('if your disability')]),
            ('card', 'g2', T('that can help'), [T('that can help'), T('work'), T('study'), T('therapy'), T('community')]),
            ('anim', 2, T('a support worker can also')), ('card', 'g3', T('the ndis doesnt pay'), [T('the ndis doesnt pay'), T('everyday')]),
            ('anim', 3, T('check your plan')), ('end', 4, T('save this'))]

def v04(v, T):
    v.staged('g1', 'dark', [big(230, 'Don&#39;t <span class="l">wait.</span>', 170, CREAM)] + rows(600, [(ICON['mobile'], 'Check your budget', 'in the my NDIS app'), (ICON['talk'], 'Talk to someone', 'coordinator or plan manager')], left=110))
    v.staged('g2', 'lav', [big(250, 'Call the <span class="p">NDIA</span>', 150), phone(560).replace('0433 604 507', '1800 800 110')])
    v.staged('g3', 'beige', [big(220, 'Providers <span class="p">can&#39;t</span><br>charge', 140), note(720, 'for supports your plan', 'can&#39;t pay for', LAV)])
    v.staged('end', None, end_note('Running low?', 'Don&#39;t wait.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('dont wait'), [T('dont wait'), T('first check'), T('then talk')]),
            ('anim', 2, T('if your needs')), ('card', 'g2', T('call them on'), [T('call them on'), T('call them on') + 0.6]),
            ('anim', 3, T('keep notes')), ('card', 'g3', T('your providers'), [T('your providers'), T('for supports')]), ('end', 4, T('save this'))]

def v05(v, T):
    v.staged('g1', 'lav', [big(200, 'Check it<br><span class="p">yourself.</span>', 140)] + rows(560, [(ICON['mobile'], 'Open my NDIS', 'app or portal'), (ICON['lock'], 'Log in', 'with myGov'), (ICON['coins'], 'Go to your budget', '')], left=150, text=DARK, sub=PURPLE, line=PURPLE, gap=260))
    bar = (f'<div style="position:absolute;left:140px;top:640px;width:800px;height:150px;border:4px solid {INK};border-radius:20px;{TX()};overflow:hidden">'
           f'<div style="position:absolute;left:0;top:0;bottom:0;width:62%;background:{PURPLE}"></div></div>')
    v.staged('g2', 'dark', [big(230, 'Your <span class="l">budget</span>', 150, CREAM) + bar,
                            S(830, '&#9650; Spent', 60, LILAC).replace('left:0;', 'left:-230px;'), S(830, 'Left &#9650;', 60, CREAM).replace('left:0;', 'left:330px;'),
                            note(990, 'For each part', 'of your plan', CREAM)])
    v.staged('end', None, end_note('Know what&#39;s left.', 'Check every month.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('you can check'), [T('you can check'), T('open the'), T('login'), T('go to your')]),
            ('card', 'g2', T('youll see'), [T('youll see'), T('spent'), T('whats left'), T('for each part')]),
            ('anim', 2, T('plan managed')), ('anim', 3, T('check it every')), ('end', 4, T('save this'))]

def v07(v, T):
    v.staged('g1', 'lav', [big(220, 'Not <span class="p">covered:</span>')] + [tag(x, y, ICON[i], l, r) for (x, y, r), (i, l) in zip(TAGS3, [('plane', 'Flights'), ('bed', 'Hotels'), ('ticket', 'Tickets')])])
    v.staged('g2', 'dark', [big(200, 'Going<br><span class="l">overseas?</span>', 140, CREAM)] + rows(600, [(ICON['globe'], 'Extra rules', ''), (ICON['note'], 'Some supports', 'can stop if you&#39;re away long')], left=150))
    v.staged('end', None, end_note('Enjoy the trip.', 'Ask before you book.', SHARE))
    return [('anim', 1, 0), ('anim', 2, T('like a support worker')), ('card', 'g1', T('but the ndis'), [T('but the ndis'), T('flights'), T('hotels'), T('or tickets')]),
            ('card', 'g2', T('going overseas'), [T('going overseas'), T('there are extra'), T('and some supports')]),
            ('anim', 3, T('talk to your provider')), ('end', 4, T('save this'))]

def v08(v, T):
    v.staged('g1', 'lav', [big(330, 'Core', 220, PURPLE), note(720, 'Everyday', 'support', CREAM, x=290, w=500)])
    v.staged('g2', 'dark', [big(300, 'Capacity<br><span class="l">Building</span>', 170, CREAM), note(820, 'Build skills,', 'do more yourself', CREAM)])
    v.staged('g3', 'beige', [big(260, 'Capital', 200, PURPLE)] + [tag(x, y, ICON[i], l, r) for (x, y, r), (i, l) in zip(TAGS2, [('walker', 'Equipment'), ('home', 'Home changes')])])
    v.staged('g4', 'lav', [big(220, 'Core: <span class="p">often flexible</span>', 120)] + rows(560, [(ICON['heart'], 'Capacity Building', 'usually set'), (ICON['home'], 'Capital', 'usually set')], left=170, text=DARK, sub=PURPLE, line=PURPLE))
    v.staged('end', None, end_note('Three parts.', 'One plan.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('core is for'), [T('core is for'), T('everyday')]), ('anim', 2, T('like help at home')),
            ('card', 'g2', T('capacity building'), [T('capacity building'), T('helps you build')]), ('anim', 3, T('like therapy')),
            ('card', 'g3', T('capital is for'), [T('capital is for'), T('equipment'), T('changes to your home')]),
            ('card', 'g4', T('core money'), [T('core money'), T('the other two'), T('the other two') + 0.5]), ('end', 4, T('save this'))]

def v09(v, T):
    v.staged('g1', 'lav', [big(220, 'A <span class="p">nominee</span>', 160), note(600, 'Someone the NDIA appoints', 'to act for you', CREAM), note(900, 'If you need help', 'making decisions', CREAM, rot=1)])
    v.staged('g2', 'dark', [big(380, 'Most people<br><span class="l">don&#39;t need one.</span>', 140, CREAM)])
    v.staged('g3', 'beige', [big(250, 'The NDIA<br><span class="p">decides.</span>', 160), note(760, 'You stay at the centre', 'of your decisions', LAV)])
    v.staged('end', None, end_note('Your life.', 'Your decisions.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('a nominee is'), [T('a nominee is'), T('appoints'), T('if you need help')]),
            ('card', 'g2', T('most people'), [T('most people')]), ('anim', 2, T('family and friends')), ('anim', 3, T('you can ask for')),
            ('card', 'g3', T('the ndia decides'), [T('the ndia decides'), T('you stay')]), ('end', 4, T('save this'))]

def v10(v, T):
    v.staged('g1', 'lav', [big(250, 'The NDIS<br><span class="p">may pay</span>', 160), note(760, 'for home changes you need', 'because of your disability', CREAM)])
    v.staged('g2', 'dark', [big(230, 'Small or <span class="l">big?</span>', 150, CREAM)] + [tag(x, y, ICON[i], l, r, size=52) for (x, y, r), (i, l) in zip(TAGS2, [('rail', 'Small: simpler'), ('ramp', 'Big: more steps')])])
    v.staged('g3', 'beige', [big(230, 'Start <span class="p">here:</span>')] + rows(580, [(ICON['talk'], 'Your therapist', ''), (ICON['group'], 'Or your coordinator', '')], left=170, text=DARK, sub=PURPLE, line=PURPLE))
    v.staged('end', None, end_note('Safer at home.', 'Ask for help.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('the ndis may'), [T('the ndis may'), T('for home changes')]),
            ('card', 'g2', T('small changes'), [T('small changes'), T('like grab'), T('bigger changes')]), ('anim', 2, T('often a report')),
            ('card', 'g3', T('start by talking'), [T('start by talking'), T('therapist', 2), T('support coordinator')]), ('anim', 3, T('they can help')), ('end', 4, T('save this'))]

def v11(v, T):
    v.staged('g1', 'lav', [big(250, 'You can<br><span class="p">stay on it.</span>', 160), note(780, 'No need to move', 'to aged care at 65', CREAM)])
    v.staged('g2', 'dark', [big(230, 'Aged care<br><span class="l">instead?</span>', 150, CREAM), note(780, 'Then you', 'leave the NDIS', CREAM)])
    v.staged('g3', 'beige', [big(250, 'Not on it <span class="p">yet?</span>', 140), H(600, 'Apply before 65', 130, PURPLE) + f'<div style="position:absolute;left:220px;right:220px;top:760px;height:8px;background:{PURPLE};border-radius:4px;transform:rotate(-1deg)"></div>'])
    v.staged('end', None, end_note('Your choice.', 'Your NDIS.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('you can stay'), [T('you can stay'), T('you dont have')]),
            ('card', 'g2', T('if youd like'), [T('if youd like'), T('but then')]), ('anim', 2, T('that choice')),
            ('anim', 3, T('not on the')), ('card', 'g3', T('you need to apply'), [T('you need to apply'), T('before you turn')]), ('end', 4, T('save this'))]

def v12(v, T):
    v.staged('g1', 'lav', [big(420, 'You <span class="p">decide.</span>', 200)])
    v.staged('g2', 'dark', [big(230, 'Providers', 150, CREAM)] + rows(560, [(ICON['eye'], 'Only what they need', ''), (ICON['lock'], 'Kept private', '')], left=150))
    v.staged('g3', 'beige', [big(230, 'Family can <span class="p">help?</span>', 140)] + [tag(x, y, ICON[i], l, r, size=52) for (x, y, r), (i, l) in zip(TAGS2, [('check', 'You can say yes'), ('note', 'Change your mind')])])
    v.staged('end', None, end_note('Your information.', 'Your choice.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('you decide'), [T('you decide')]), ('card', 'g2', T('your providers'), [T('your providers'), T('only see'), T('and they must')]),
            ('anim', 2, T('you can ask a')), ('anim', 3, T('want a family')), ('card', 'g3', T('you can say yes'), [T('you can say yes'), T('you can say yes') + 0.35, T('and you can change')]),
            ('end', 4, T('your information', 2))]

def v13(v, T):
    v.staged('g1', 'lav', [big(250, 'You can<br><span class="p">complain.</span>', 160), note(780, 'It won&#39;t cost you', 'anything', CREAM)])
    v.staged('g2', 'dark', [big(200, 'Still not <span class="l">fixed?</span>', 140, CREAM)] + rows(520, [(ICON['talk'], 'Tell the provider', 'they must try to fix it'), (ICON['handset'], 'NDIS Commission', '1800 035 544')], left=110, gap=320))
    v.staged('g3', 'beige', [big(330, 'It can&#39;t be used<br><span class="p">against you.</span>', 140)])
    v.staged('end', None, end_note('Speak up.', 'It&#39;s your right.', SHARE))
    return [('anim', 1, 0), ('card', 'g1', T('you can complain'), [T('you can complain'), T('it wont')]), ('anim', 2, T('you can start')),
            ('card', 'g2', T('still not fixed'), [T('still not fixed'), T('still not fixed') + 0.3, T('contact the')]),
            ('anim', 3, T('you can ask for')), ('card', 'g3', T('making a complaint'), [T('making a complaint')]), ('end', 4, T('save this'))]

BUILD = {'01': v01, '02': v02, '04': v04, '05': v05, '07': v07, '08': v08, '09': v09, '10': v10, '11': v11, '12': v12, '13': v13}
FIX = {'mom,': 'mum,', 'My': 'my', 'MyGov.': 'myGov.', 'Login': 'Log in', 'center': 'centre'}

META = {
 '01': dict(slug='family-paid', cover=('Can family', 'be paid?'), drawing='d1',
   ig="Can your mum, dad or partner be paid to support you?\n\nUsually, no. The NDIS doesn't normally pay family members for care. In some special cases the NDIA may agree, so ask them first, before you pay anyone.\n\nWhat the NDIS can pay for is a support worker, so your family gets a break.\n\nAt H&W, you can ask for a female or male worker. We speak English, Arabic, Somali, Dari and Amharic.",
   tt="Can your family be paid to support you?", tags='#FamilyCarer #SupportWorker'),
 '02': dict(slug='transport', cover=('Does the NDIS', 'pay for transport?'), drawing='d1',
   ig="Does the NDIS pay for transport?\n\nIt can. If your disability makes it hard to use public transport, your plan may include money for getting around: work, study, therapy or community activities.\n\nA support worker can also drive you, and that comes from your plan too. The NDIS doesn't pay the everyday travel costs everyone has.\n\nCheck your plan, or ask your support coordinator.",
   tt="Does the NDIS pay for transport? It can.", tags='#NDISTransport #NDISTips'),
 '04': dict(slug='money-running-out', cover=('Plan money', 'running out?'), drawing='d1',
   ig="Is your plan money running out before the plan ends? Don't wait.\n\n1. Check your budget in the my NDIS app.\n2. Talk to your support coordinator or plan manager.\n3. If your needs have changed, ask the NDIA to look at your plan again: 1800 800 110.\n\nKeep notes and reports that show what changed.",
   tt="NDIS plan money running out early? Do this.", tags='#NDISPlan #NDISTips'),
 '05': dict(slug='check-balance', cover=('How much is left', 'in my plan?'), drawing='d1',
   ig="How much money is left in your NDIS plan? You can check it yourself.\n\nOpen the my NDIS app, or the my NDIS portal on myGov. Log in and go to your plan budget. You'll see what's been spent, and what's left, for each part of your plan.\n\nPlan managed? Your plan manager can send you a statement too.\n\nCheck it every month, so there are no surprises.",
   tt="How to check what's left in your NDIS plan.", tags='#myNDIS #NDISTips'),
 '07': dict(slug='holiday', cover=('Going on holiday?', 'Your plan and travel'), drawing='d1',
   ig="Going on holiday?\n\nYour NDIS plan can still pay for your usual supports while you travel in Australia, like a support worker who comes with you. It doesn't pay for the holiday itself: flights, hotels or tickets.\n\nGoing overseas? There are extra rules, and some supports can stop if you're away for a long time.\n\nTalk to your provider and the NDIA before you book.",
   tt="Can you use your NDIS plan on holiday?", tags='#NDISTravel #NDISTips'),
 '08': dict(slug='plan-parts', cover=('Core, Capacity, Capital?', 'Your plan, explained'), drawing='d1',
   ig="Your NDIS plan has three parts. What do they mean?\n\nCore: everyday support, like help at home, getting out, and things you use every day.\nCapacity Building: build skills and do more for yourself, like therapy or support coordination.\nCapital: bigger things, like equipment or changes to your home.\n\nCore money is often flexible. The other two are usually set for what they're for.",
   tt="Core, Capacity Building, Capital: your NDIS plan explained.", tags='#NDISPlan #NDISBudget'),
 '09': dict(slug='nominee', cover=("What's a", 'plan nominee?'), drawing='d1',
   ig="What is a plan nominee, and do you need one?\n\nA nominee is someone the NDIA appoints to act for you on your plan, if you need help making decisions.\n\nMost people don't need one. Family and friends can still help you, without being a nominee.\n\nYou can ask for a nominee yourself, and say who you'd like. The NDIA decides. You stay at the centre of decisions about your life.",
   tt="What is an NDIS plan nominee?", tags='#NDISNominee #NDISTips'),
 '10': dict(slug='home-changes', cover=('Rails, ramps,', 'home changes?'), drawing='d1',
   ig="Need rails, a ramp, or changes to your bathroom?\n\nThe NDIS may pay for home changes you need because of your disability. Small changes, like grab rails, are usually simpler. Bigger changes need more steps, and often a report from an occupational therapist first.\n\nStart by talking to your therapist or support coordinator. They can help you ask.",
   tt="Can the NDIS pay for rails and ramps?", tags='#HomeModifications #NDISTips'),
 '11': dict(slug='turning-65', cover=('Turning 65?', 'Your NDIS'), drawing='d1',
   ig="Turning 65 and on the NDIS? You can stay on it.\n\nYou don't have to move to aged care when you turn 65. You can choose aged care instead, but then you leave the NDIS. That choice is yours.\n\nNot on the NDIS yet? You need to apply before you turn 65.",
   tt="Turning 65 on the NDIS? You can stay.", tags='#NDIS65 #AgedCare'),
 '12': dict(slug='privacy', cover=('Who can see', 'my NDIS info?'), drawing='d1',
   ig="Who can see your NDIS information? You decide who it's shared with.\n\nYour providers only see what they need to support you, and they must keep it private. You can ask a provider what they hold about you.\n\nWant a family member to talk to the NDIA for you? You can say yes to that, and you can change your mind.\n\nYour information. Your choice.",
   tt="Who can see your NDIS information? You decide.", tags='#NDISRights #Privacy'),
 '13': dict(slug='complaints', cover=('Unhappy with', 'a provider?'), drawing='d1',
   ig="Not happy with your provider? You can complain, and it won't cost you anything.\n\nStart by telling the provider. They must listen and try to fix it.\n\nStill not fixed? Contact the NDIS Quality and Safeguards Commission on 1800 035 544. You can ask for an interpreter.\n\nMaking a complaint can't be used against you.",
   tt="Unhappy with your NDIS provider? You can complain.", tags='#NDISRights #NDISCommission'),
}
