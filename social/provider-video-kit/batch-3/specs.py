# Batch 3 provider videos (Jan 2027): cards, scene timing (by spoken phrase), end notes, covers and post captions.
from kit import *

def note(y, small, big, col=CREAM, x=150, w=780, h=230, rot=-1):
    return paper(x, y, w, h, f'<div class="s" style="font-size:50px">{small}</div><div class="h p" style="font-size:70px;text-align:center">{big}</div>', rot, col)
def big(y, txt, size=150, color=DARK): return H(y, txt, size, color)
TAGS2 = [(150, 600, -3), (570, 620, 2)]
TAGS3 = [(150, 560, -3), (570, 580, 2), (360, 900, -1)]
def tags(spots, items, size=58): return [tag(x, y, ICON[i], l, r, size=size) for (x, y, r), (i, l) in zip(spots, items)]
DK = dict(text=DARK, sub=PURPLE, line=PURPLE)
SHARE = 'Share it with someone who needs it.'
def end(a, b): return end_note(a, b, SHARE)

def v01(v, T):
    v.staged('g1', 'dark', [big(200, 'Write it <span class="l">down</span>', 140, CREAM)] + rows(500, [(ICON['heart'], 'Your medicines', ''), (ICON['walker'], 'Your equipment', ''), (ICON['handset'], 'Phone numbers', '')], left=150, gap=260))
    v.staged('g2', 'lav', [big(250, 'Ask your<br><span class="p">providers</span>', 150), note(760, 'How will my supports', 'keep going in a storm?')])
    v.staged('g3', 'beige', [big(200, 'In a <span class="p">storm</span>', 150)] + rows(520, [(ICON['home'], 'Storm damage?', 'SES 132 500'), (ICON['handset'], 'Life in danger?', 'Call 000')], left=150, gap=320, **DK))
    v.staged('end', None, end('Be ready.', 'Stay safe.'))
    return [('anim', 1, 0), ('anim', 2, T('make a plan')), ('card', 'g1', T('write down'), [T('write down'), T('your medicines'), T('your equipment'), T('and important')]),
            ('anim', 3, T('keep your phone')), ('card', 'g2', T('ask your providers'), [T('ask your providers'), T('how your supports')]),
            ('card', 'g3', T('storm damage'), [T('storm damage'), T('storm damage') + 0.4, T('if a life')]), ('end', 4, T('save this'))]

def v02(v, T):
    v.staged('g1', 'lav', [big(250, 'Not <span class="p">covered:</span>', 160), note(700, 'Normal costs every family has', 'holiday care, outings')])
    v.staged('g2', 'dark', [big(250, 'It <span class="l">may</span> pay', 170, CREAM), note(700, 'for the extra support', 'your child needs')])
    v.staged('end', None, end('Enjoy the holidays.', 'Check the plan.'))
    return [('anim', 1, 0), ('card', 'g1', T('the ndis doesnt'), [T('the ndis doesnt'), T('like holiday')]),
            ('card', 'g2', T('but it may'), [T('but it may'), T('because of their')]), ('anim', 2, T('like a support')),
            ('anim', 3, T('check your')), ('end', 4, T('save this'))]

def v03(v, T):
    v.staged('g1', 'dark', [big(200, 'Never <span class="l">share</span>', 150, CREAM)] + rows(500, [(ICON['lock'], 'Your myGov password', ''), (ICON['coins'], 'Your bank details', '')], left=110))
    v.staged('g2', 'lav', [big(230, 'Red <span class="p">flags</span>', 170)] + tags(TAGS2, [('note', 'Pressure to sign'), ('coins', 'Gifts or cash')], 54))
    v.staged('g3', 'beige', [big(200, 'Not <span class="p">sure?</span>', 150)] + rows(520, [(ICON['handset'], 'Call the NDIA', '1800 800 110'), (ICON['eye'], 'Report a scam', '1800 650 717')], left=110, gap=320, **DK))
    v.staged('end', None, end('Not sure?', 'Hang up.'))
    return [('anim', 1, 0), ('card', 'g1', T('never share'), [T('never share'), T('mygov'), T('or your bank')]), ('anim', 2, T('dont sign')),
            ('card', 'g2', T('and be careful'), [T('and be careful'), T('and be careful') + 0.5, T('gifts')]), ('anim', 3, T('not sure')),
            ('card', 'g3', T('hang up'), [T('hang up'), T('call the ndia'), T('to report')]), ('end', 4, T('save this'))]

def v04(v, T):
    v.staged('g1', 'lav', [big(200, 'Start <span class="p">here</span>', 160)] + rows(520, [(ICON['handset'], 'Call the NDIA', '1800 800 110'), (ICON['talk'], 'Or a local area', 'coordinator')], left=110, gap=320, **DK))
    v.staged('g2', 'dark', [big(180, 'You <span class="l">need to:</span>', 140, CREAM)] + rows(440, [(ICON['calendar'], 'Be under 65', ''), (ICON['home'], 'Live in Australia', ''), (ICON['check'], 'Be a citizen or PR', 'or have a protected visa')], left=110, gap=270))
    v.staged('g3', 'beige', [big(250, 'Then <span class="p">show</span>', 160), note(700, 'how your disability', 'affects daily life', LAV)])
    v.staged('end', None, end('Ready to apply?', 'You&#39;re not alone.'))
    return [('anim', 1, 0), ('card', 'g1', T('call the ndia'), [T('call the ndia'), T('call the ndia') + 0.3, T('or talk')]), ('anim', 2, T('youll fill')),
            ('card', 'g2', T('to apply'), [T('to apply'), T('under 65'), T('and live'), T('you also need')]),
            ('card', 'g3', T('then you show'), [T('then you show'), T('affects')]), ('anim', 3, T('need help')), ('end', 4, T('save this'))]

def v05(v, T):
    v.staged('g1', 'lav', [big(230, 'From your <span class="p">doctor</span>', 140), note(700, 'or a specialist', 'who knows you well')])
    v.staged('g2', 'dark', [big(190, 'How it affects<br><span class="l">daily life</span>', 130, CREAM)] + tags(TAGS3, [('walker', 'Moving'), ('talk', 'Talking'), ('shower', 'Self-care')]))
    v.staged('end', None, end('Good proof.', 'Clear answers.'))
    return [('anim', 1, 0), ('card', 'g1', T('youll need reports'), [T('youll need reports'), T('who knows')]), ('anim', 2, T('they should say')),
            ('card', 'g2', T('most important'), [T('most important'), T('like moving'), T('talking with'), T('looking after')]),
            ('anim', 3, T('ask your doctor')), ('end', 4, T('save this'))]

def v06(v, T):
    v.staged('g1', 'dark', [big(180, 'A support <span class="l">must:</span>', 140, CREAM)] + rows(440, [(ICON['heart'], 'Link to your disability', ''), (ICON['coins'], 'Be value for money', ''), (ICON['check'], 'Be likely to help', '')], left=110, gap=270))
    v.staged('g2', 'lav', [big(230, 'It <span class="p">can&#39;t</span> be:', 160)] + tags(TAGS2, [('book', 'Health or school'), ('bag', 'Rent or groceries')], 52))
    v.staged('end', None, end('Your disability.', 'Your supports.'))
    return [('anim', 1, 0), ('anim', 2, T('its how')), ('card', 'g1', T('a support must'), [T('a support must'), T('be linked'), T('good value'), T('and likely')]),
            ('anim', 3, T('and it cant')), ('card', 'g2', T('like health'), [T('like health'), T('like health') + 0.3, T('it also cant')]), ('end', 4, T('save this'))]

def v07(v, T):
    v.staged('g1', 'lav', [big(260, 'Agency', 190, PURPLE), note(700, 'The NDIA pays.', 'Registered providers only')])
    v.staged('g2', 'dark', [big(260, '<span class="l">Plan</span>', 190, CREAM), note(700, 'A plan manager pays.', 'Registered or not')])
    v.staged('g3', 'beige', [big(260, 'Self', 190, PURPLE), note(700, 'You pay and claim.', 'Most choice, more paperwork', LAV)])
    v.staged('g4', 'lav', [big(230, 'H&amp;W works with<br><span class="p">all three</span>', 130), phone(700)])
    v.staged('end', None, end('Your plan.', 'Your choice.'))
    return [('anim', 1, 0), ('card', 'g1', T('agency-managed', 2), [T('agency-managed', 2), T('you can only')]), ('anim', 2, T('plan-managed', 2)),
            ('card', 'g2', T('a plan manager'), [T('a plan manager'), T('you can use')]), ('anim', 3, T('self-managed', 2)),
            ('card', 'g3', T('you pay and'), [T('you pay and'), T('most choice')]), ('card', 'g4', T('at h'), [T('at h'), T('call us')]), ('end', 4, T('save this'))]

def v08(v, T):
    v.staged('g1', 'lav', [big(230, 'Local Area<br><span class="p">Coordinator</span>', 140), note(780, 'Works with the NDIS', 'in your community')])
    v.staged('g2', 'dark', [big(200, 'They can <span class="l">help:</span>', 140, CREAM)] + rows(470, [(ICON['note'], 'Apply', ''), (ICON['book'], 'Use your plan', ''), (ICON['group'], 'Find groups', '')], left=200, gap=260))
    v.staged('g3', 'beige', [big(230, 'Children <span class="p">under 9?</span>', 140), note(700, 'An early childhood', 'partner', LAV)])
    v.staged('end', None, end('Ask your LAC.', 'They can help.'))
    return [('anim', 1, 0), ('card', 'g1', T('is a local'), [T('is a local'), T('they work')]), ('anim', 2, T('they can help')),
            ('card', 'g2', T('help you understand'), [T('help you understand'), T('help you understand') + 0.2, T('and use'), T('they can also')]),
            ('card', 'g3', T('for children'), [T('for children'), T('early childhood')]), ('anim', 3, T('an lac cant')), ('end', 4, T('save this'))]

def v09(v, T):
    v.staged('g1', 'lav', [big(220, 'Agency or plan<br><span class="p">managed?</span>', 140), note(780, 'No charging more', 'than the price limit')])
    v.staged('g2', 'dark', [big(330, 'No extra fees<br><span class="l">on top.</span>', 150, CREAM)])
    v.staged('g3', 'beige', [big(250, 'Self <span class="p">managed?</span>', 150), note(700, 'Different rules.', 'Check first.', LAV)])
    v.staged('end', None, end('Know the limit.', 'Ask questions.'))
    return [('anim', 1, 0), ('card', 'g1', T('if your plan'), [T('if your plan'), T('providers cant')]), ('card', 'g2', T('they also cant'), [T('they also cant')]),
            ('anim', 2, T('self-managed')), ('card', 'g3', T('different rules'), [T('different rules'), T('so check')]), ('anim', 3, T('read your')), ('end', 4, T('save this'))]

def v10(v, T):
    v.staged('g1', 'lav', [big(250, 'Short <span class="p">notice?</span>', 160), note(700, 'Providers can', 'charge for it')])
    v.staged('g2', 'dark', [big(230, 'Less than<br><span class="l">2 business days</span>', 130, CREAM), note(760, 'Clear days,', 'before the support')])
    v.staged('g3', 'beige', [big(250, 'Only <span class="p">if</span>', 170), note(650, 'it&#39;s in your', 'service agreement', LAV)])
    v.staged('end', None, end('Can&#39;t make it?', 'Tell them early.'))
    return [('anim', 1, 0), ('anim', 2, T('you might')), ('card', 'g1', T('if you cancel'), [T('if you cancel'), T('providers can')]),
            ('card', 'g2', T('thats usually'), [T('thats usually'), T('clear business')]), ('card', 'g3', T('but only'), [T('but only'), T('service agreement')]),
            ('anim', 3, T('so read')), ('end', 4, T('save this'))]

def v11(v, T):
    v.staged('g1', 'lav', [big(250, 'It <span class="p">can</span>', 190), note(700, 'if it&#39;s linked to', 'your disability')])
    v.staged('g2', 'dark', [big(160, 'Like:', 140, CREAM)] + rows(380, [(ICON['home'], 'Occupational', ''), (ICON['talk'], 'Speech', ''), (ICON['walker'], 'Physio', ''), (ICON['heart'], 'Psychology', '')], left=200, gap=240))
    v.staged('g3', 'beige', [big(230, 'Short-term <span class="p">health?</span>', 130), note(700, 'Usually Medicare', 'or the health system', LAV)])
    v.staged('g4', 'lav', [big(230, 'H&amp;W offers<br><span class="p">therapy services</span>', 130), phone(700)])
    v.staged('end', None, end('Build skills.', 'Do more.'))
    return [('anim', 1, 0), ('card', 'g1', T('it can'), [T('it can'), T('if its linked')]), ('anim', 2, T('and helps you')),
            ('card', 'g2', T('like occupational'), [T('like occupational'), T('like occupational') + 0.2, T('speech'), T('physio'), T('or psychology')]),
            ('anim', 3, T('its usually in')), ('card', 'g3', T('therapy for'), [T('therapy for'), T('is usually paid')]),
            ('card', 'g4', T('at h'), [T('at h'), T('call us')]), ('end', 4, T('save this'))]

def v12(v, T):
    v.staged('g1', 'lav', [big(250, 'The food itself?<br><span class="p">No.</span>', 150), note(780, 'Groceries are an', 'everyday cost')])
    v.staged('g2', 'dark', [big(230, 'May be <span class="l">funded:</span>', 140, CREAM)] + rows(560, [(ICON['bag'], 'Help to shop', ''), (ICON['pot'], 'Help to cook', '')], left=170))
    v.staged('g3', 'beige', [big(230, 'Meal <span class="p">delivery?</span>', 150)] + tags(TAGS2, [('check', 'NDIS: making it'), ('coins', 'You: the food')], 52))
    v.staged('end', None, end('Shop. Cook.', 'Eat well.'))
    return [('anim', 1, 0), ('card', 'g1', T('the food itself'), [T('the food itself'), T('groceries')]), ('anim', 2, T('but it may')),
            ('card', 'g2', T('help to shop'), [T('help to shop'), T('help to shop') + 0.2, T('and cook')]), ('anim', 3, T('if your disability')),
            ('card', 'g3', T('meal delivery'), [T('meal delivery'), T('the preparation'), T('you still pay')]), ('end', 4, T('save this'))]

def v13(v, T):
    v.staged('g1', 'lav', [big(250, 'The NDIS<br><span class="p">may pay</span>', 160), note(760, 'if your disability', 'makes these jobs hard')])
    v.staged('g2', 'dark', [big(200, 'Not <span class="l">covered:</span>', 150, CREAM)] + rows(500, [(ICON['group'], 'Jobs others at home', 'would normally do'), (ICON['cross'], 'Big landscaping', '')], left=110, gap=320))
    v.staged('g3', 'lav', [big(230, 'H&amp;W can help with<br><span class="p">daily living</span>', 120), phone(700)])
    v.staged('end', None, end('A tidy home.', 'A safer home.'))
    return [('anim', 1, 0), ('card', 'g1', T('the ndis may'), [T('the ndis may'), T('if your disability')]), ('anim', 2, T('like cleaning')),
            ('anim', 3, T('or basic')), ('card', 'g2', T('it wont pay'), [T('it wont pay'), T('it wont pay') + 0.3, T('or for big')]),
            ('card', 'g3', T('at h'), [T('at h'), T('call us')]), ('end', 4, T('save this'))]

def v14(v, T):
    v.staged('g1', 'lav', [big(250, 'Yes, you can<br><span class="p">ask.</span>', 160), note(780, 'It&#39;s your choice', 'who supports you')])
    v.staged('g2', 'lav', [big(220, 'At H&amp;W,<br><span class="p">ask for a</span>', 140), tag(150, 640, ICON['person_f'], 'Female worker', -3, h=330, size=56), tag(570, 660, ICON['person_m'], 'Male worker', 2, h=330, size=56)])
    g = greetings()
    v.staged('g3', 'beige', [big(230, 'We <span class="p">speak:</span>') + g[0]] + g[1:])
    v.staged('g4', 'lav', [big(230, 'Call <span class="p">us</span>', 170) + phone(520), note(860, 'We reply within', '2 business hours')])
    v.staged('end', None, end('Your choice.', 'Your worker.'))
    return [('anim', 1, 0), ('card', 'g1', T('yes you can'), [T('yes you can'), T('its your choice')]), ('anim', 2, T('many people')), ('anim', 3, T('tell your provider')),
            ('card', 'g2', T('at hw'), [T('at hw'), T('female', 2), T('male', 2)]),
            ('card', 'g3', T('we speak'), [T('we speak'), T('arabic'), T('somali'), T('dari'), T('and amharic')]),
            ('card', 'g4', T('call us'), [T('call us'), T('we reply')]), ('end', 4, T('save this'))]

def v15(v, T):
    v.staged('g1', 'lav', [big(180, 'Health <span class="p">system</span>', 150)] + rows(450, [(ICON['heart'], 'GP and hospital', ''), (ICON['note'], 'Medicines', ''), (ICON['bed'], 'Treatment when sick', '')], left=110, gap=270, **DK))
    v.staged('g2', 'dark', [big(180, 'The <span class="l">NDIS</span>', 150, CREAM)] + rows(450, [(ICON['home'], 'Help at home', ''), (ICON['walker'], 'Equipment', ''), (ICON['book'], 'Building skills', '')], left=110, gap=270))
    v.staged('end', None, end('Health or disability?', 'Ask first.'))
    return [('anim', 1, 0), ('card', 'g1', T('healthcare is'), [T('healthcare is'), T('like your gp'), T('medicines'), T('and treatment')]),
            ('anim', 2, T('the ndis is for')), ('card', 'g2', T('like help at'), [T('like help at'), T('like help at') + 0.2, T('equipment'), T('and building')]),
            ('anim', 3, T('not sure')), ('end', 4, T('save this'))]

def v16(v, T):
    v.staged('g1', 'lav', [big(200, 'Tell your <span class="p">team</span>', 150)] + rows(500, [(ICON['person_f'], 'Your providers', ''), (ICON['talk'], 'Your coordinator', '')], left=170, **DK))
    v.staged('g2', 'dark', [big(230, 'Some supports<br><span class="l">may keep going</span>', 130, CREAM), note(760, 'like help', 'to communicate')])
    v.staged('g3', 'beige', [big(200, 'Going <span class="p">home?</span>', 150)] + rows(500, [(ICON['person_f'], 'Extra support?', ''), (ICON['home'], 'Changes at home?', '')], left=150, **DK))
    v.staged('end', None, end('Plan ahead.', 'Ask early.'))
    return [('anim', 1, 0), ('card', 'g1', T('tell your providers'), [T('tell your providers'), T('tell your providers') + 0.2, T('and your support')]),
            ('anim', 2, T('the hospital looks')), ('card', 'g2', T('but some'), [T('but some'), T('like help')]), ('anim', 3, T('before you go')),
            ('card', 'g3', T('will you need'), [T('will you need'), T('extra support'), T('or changes')]), ('end', 4, T('save this'))]

def v17(v, T):
    v.staged('g1', 'lav', [big(250, 'Your plan<br><span class="p">comes too</span>', 160), note(780, 'Anywhere in', 'Australia')])
    v.staged('g2', 'dark', [big(200, 'Tell the <span class="l">NDIA</span>', 150, CREAM)] + rows(500, [(ICON['mobile'], 'my NDIS app', ''), (ICON['handset'], '1800 800 110', '')], left=170))
    v.staged('g3', 'beige', [big(250, 'New <span class="p">area?</span>', 160), note(700, 'Your coordinator can help', 'find new providers', LAV)])
    v.staged('g4', 'lav', [big(200, 'H&amp;W support<br><span class="p">coordination</span>', 130)] + tags(TAGS3, [('globe', 'NSW'), ('globe', 'VIC'), ('globe', 'WA')]))
    v.staged('end', None, end('New home.', 'Same plan.'))
    return [('anim', 1, 0), ('card', 'g1', T('your ndis plan'), [T('your ndis plan'), T('anywhere')]), ('anim', 2, T('tell the ndia')),
            ('card', 'g2', T('you can do'), [T('you can do'), T('my ndis app'), T('or call')]), ('anim', 3, T('you might need')),
            ('card', 'g3', T('your support coordinator'), [T('your support coordinator'), T('find them')]),
            ('card', 'g4', T('at h'), [T('at h'), T('new south'), T('victoria'), T('western')]), ('end', 4, T('save this'))]

def v18(v, T):
    v.staged('g1', 'lav', [big(230, 'Psychosocial<br><span class="p">disability</span>', 150), note(780, 'Likely permanent,', 'big impact on daily life')])
    v.staged('g2', 'dark', [big(250, 'Treatment?', 160, CREAM), note(650, 'That&#39;s the', 'health system')])
    v.staged('g3', 'beige', [big(180, 'Recovery <span class="p">support</span>', 140)] + rows(450, [(ICON['talk'], 'Recovery coach', ''), (ICON['home'], 'Help at home', ''), (ICON['group'], 'Getting out', '')], left=150, gap=270, **DK))
    v.staged('end', None, end('Recovery matters.', 'Support helps.'))
    return [('anim', 1, 0), ('anim', 2, T('it can for')), ('card', 'g1', T('this is called'), [T('this is called'), T('its a mental')]),
            ('card', 'g2', T('the ndis doesnt'), [T('the ndis doesnt'), T('thats the')]), ('anim', 3, T('but it can')),
            ('card', 'g3', T('like a recovery'), [T('like a recovery'), T('like a recovery') + 0.3, T('help at home'), T('or getting')]), ('end', 4, T('save this'))]

def v19(v, T):
    v.staged('g1', 'lav', [big(220, 'Specialist Disability<br><span class="p">Accommodation</span>', 120), note(760, 'Housing built for', 'very high support needs')])
    v.staged('g2', 'dark', [big(230, 'Two <span class="l">parts</span>', 160, CREAM)] + tags(TAGS2, [('home', 'SDA: the home'), ('person_f', 'Support: separate')], 52))
    v.staged('g3', 'beige', [big(250, 'You&#39;ll <span class="p">need</span>', 160), note(700, 'Reports, like', 'from an OT', LAV)])
    v.staged('end', None, end('The right home.', 'Built for you.'))
    return [('anim', 1, 0), ('card', 'g1', T('it stands for'), [T('it stands for'), T('its housing')]), ('anim', 2, T('only a small')),
            ('card', 'g2', T('sda pays'), [T('sda pays'), T('sda pays') + 0.3, T('support in the')]), ('anim', 3, T('youll usually')),
            ('card', 'g3', T('like from'), [T('like from'), T('like from') + 0.4]), ('end', 4, T('save this'))]

BUILD = {f'{i:02d}': f for i, f in enumerate([v01, v02, v03, v04, v05, v06, v07, v08, v09, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19], 1)}
FIX = {'MyGov': 'myGov', 'MyGov.': 'myGov.', 'My': 'my', 'Healthcare': 'Health care', 'center': 'centre'}
# misheard runs (as whisper wrote them) -> what the narrator said
WFIX = {'01': [('1 -3 -2 -500.', '132 500.')], '05': [('NDIS,', 'NDIS?')], '07': [('agency -managed,', 'Agency -managed,'), ('plan -manager', 'plan manager')],
        '10': [('Cancel to support', 'Cancelled a support'), ('minute.', 'minute?')], '14': [('Agent W,', 'H&W,')],
        '15': [('NDIS, or Medicare, who', 'NDIS or Medicare? Who')], '16': [('hospital,', 'hospital?'), ('early,', 'early.'), ('save', 'Save')],
        '17': [('interstate.', 'interstate?')], '19': [('needs, only', 'needs. Only'), ('NDA -esque', 'NDIS')]}

import plan as _plan
_CAP = {
 '01': ("Storm season is here. Is your emergency plan ready?\n\nMake a plan with your family and your providers. Write down your medicines, your equipment and important phone numbers. Keep your phone and equipment batteries charged.\n\nAsk your providers how your supports will keep going in a storm.\n\nStorm damage? Call the SES on 132 500. If a life is in danger, call 000.",
        "Storm season and the NDIS: is your plan ready?", '#StormSeason #EmergencyPlan'),
 '02': ("School holidays: can the NDIS help your child?\n\nThe NDIS doesn't pay for the normal costs every family has, like holiday care fees or outings.\n\nBut it may pay for the extra support your child needs because of their disability, like a support worker so they can join a holiday program.\n\nCheck your child's plan, or ask your support coordinator.",
        "School holidays: can the NDIS help your child?", '#SchoolHolidays #NDISKids'),
 '03': ("Someone calling or texting for your NDIS details? Be careful.\n\nNever share your myGov password or your bank details. The NDIA won't ask for your password.\n\nDon't sign anything you don't understand. Be careful of anyone offering gifts or cash to change provider.\n\nNot sure? Hang up and call the NDIA on 1800 800 110. To report a scam, call 1800 650 717.",
        "Someone asking for your NDIS details? Be careful.", '#ScamAlert #NDISRights'),
 '04': ("How do you apply for the NDIS?\n\nCall the NDIA on 1800 800 110, or talk to a local area coordinator. You'll fill in an access request form.\n\nYou need to be under 65 and live in Australia, and be an Australian citizen, a permanent resident, or hold a Protected Special Category Visa.\n\nThen you show how your disability affects your daily life. Someone you trust can help you apply.",
        "How to apply for the NDIS.", '#NDISAccess #NDISTips'),
 '05': ("Applying for the NDIS? Here's the proof you need.\n\nReports from a doctor or specialist who knows you well. They should say what your disability is, and that it's likely to be permanent.\n\nMost important: how it affects your daily life. Moving around, talking with people, looking after yourself, or learning.\n\nAsk your doctor to fill in the form, or attach recent reports.",
        "Applying for the NDIS? The proof you need.", '#NDISAccess #NDISTips'),
 '06': ("What does \"reasonable and necessary\" mean?\n\nIt's how the NDIS decides what it will pay for. A support must be linked to your disability, be good value for money, and be likely to help you.\n\nIt can't be something another service should pay for, like health or school. And it can't be an everyday cost, like rent or groceries.",
        "Reasonable and necessary: what it means.", '#NDISPlan #NDISTips'),
 '07': ("Agency managed, plan managed or self managed. What's the difference?\n\nAgency managed: the NDIA pays your providers. You can only use registered providers.\nPlan managed: a plan manager pays your invoices. You can use registered and unregistered providers.\nSelf managed: you pay and claim it back. Most choice, but more paperwork.\n\nAt H&W, we work with all three.",
        "Agency, plan or self managed: the difference.", '#PlanManagement #NDISTips'),
 '08': ("What's an LAC?\n\nA local area coordinator. They work with the NDIS in your community. They can help you apply, and help you understand and use your plan. They can also link you with community groups and other services.\n\nFor children under 9, it's an early childhood partner.\n\nAn LAC can't be your provider.",
        "What is an NDIS LAC?", '#LAC #NDISTips'),
 '09': ("Can a provider charge you more than the NDIS price limit?\n\nIf your plan is agency managed or plan managed, no. Providers can't charge more than the price limit for a support, and they can't add extra fees on top.\n\nSelf managed? Different rules apply, so check before you agree.\n\nRead your service agreement, and ask questions.",
        "Can a provider charge more than the NDIS price limit?", '#NDISPricing #NDISRights'),
 '10': ("Cancelled a support at the last minute? You might still be charged.\n\nIf you cancel with short notice, providers can charge for it. That's usually less than two clear business days before.\n\nBut only if it's in your service agreement.\n\nRead your agreement, and give as much notice as you can.",
        "Cancelled an NDIS support late? Will you pay?", '#ServiceAgreement #NDISTips'),
 '11': ("Does the NDIS pay for therapy?\n\nIt can, if it's linked to your disability and helps you do more for yourself. Like occupational therapy, speech therapy, physio or psychology. It's usually in the Capacity Building part of your plan.\n\nTherapy for a short term health problem is usually paid by Medicare or the health system.\n\nAt H&W, we offer therapy services.",
        "Does the NDIS pay for therapy?", '#NDISTherapy #NDISTips'),
 '12': ("Does the NDIS pay for food?\n\nThe food itself, no. Groceries are an everyday cost.\n\nBut it may pay for help to shop and cook, if your disability makes that hard. Meal delivery? The NDIS may pay for the preparation and delivery. You still pay for the food.\n\nSpecial diet needs because of your disability? Ask your support coordinator.",
        "Does the NDIS pay for food?", '#NDISTips #DailyLiving'),
 '13': ("Need help with cleaning or the garden?\n\nThe NDIS may pay for help around the house if your disability makes these jobs hard. Like cleaning, laundry, or basic yard work like mowing.\n\nIt won't pay for jobs someone else in your home would normally do, or for big landscaping jobs.\n\nAt H&W, our support workers can help with daily living.",
        "Cleaning and gardening: can the NDIS help?", '#DailyLiving #NDISTips'),
 '14': ("Can you choose a female or male support worker? Yes, you can ask.\n\nIt's your choice who supports you. Many people feel more comfortable with a worker of the same gender, especially for personal care. Tell your provider what you need.\n\nAt H&W, you can ask for a female or male worker. We speak English, Arabic, Somali, Dari and Amharic.",
        "Can you choose a female or male support worker?", '#SupportWorker #NDISRights'),
 '15': ("NDIS or Medicare? Who pays for what?\n\nHealth care is usually Medicare and the health system: your GP, hospital, medicines, and treatment when you're sick.\n\nThe NDIS is for support you need because of your disability: help at home, equipment, building skills.\n\nNot sure who pays? Ask your support coordinator or your local area coordinator.",
        "NDIS or Medicare: who pays?", '#Medicare #NDISTips'),
 '16': ("Going into hospital? Here's what to do with your NDIS supports.\n\nTell your providers and your support coordinator. The hospital looks after your health care, but some disability supports may keep going, like help to communicate.\n\nBefore you go home, plan ahead. Will you need extra support, or changes at home? Ask early.",
        "Going into hospital? Your NDIS supports.", '#Hospital #NDISTips'),
 '17': ("Moving house or moving interstate? Your NDIS plan comes with you, anywhere in Australia.\n\nTell the NDIA your new address in the my NDIS app, or call 1800 800 110.\n\nYou might need new providers in your new area. Your support coordinator can help you find them.\n\nAt H&W, our support coordination also works with clients in NSW, VIC and WA.",
        "Moving interstate? Your NDIS plan comes too.", '#SupportCoordination #NDISTips'),
 '18': ("Can the NDIS help with mental health? It can, for some people.\n\nThis is called psychosocial disability: a mental health condition that's likely to be permanent and has a big impact on daily life.\n\nThe NDIS doesn't pay for treatment. That's the health system. But it can fund support for recovery, like a recovery coach, help at home, or getting out in the community.",
        "Mental health and the NDIS.", '#Psychosocial #MentalHealth'),
 '19': ("What is SDA?\n\nSpecialist Disability Accommodation: housing built for people with very high support needs. Only a small number of NDIS participants get it.\n\nSDA pays for the home itself, not your support. Support in the home is funded separately.\n\nYou'll usually need reports, like from an occupational therapist, to show you need it.",
        "What is NDIS SDA?", '#SDA #NDISHousing'),
}
META = {n: dict(slug=_plan.V[n]['slug'], cover=_plan.V[n]['cover'], drawing='d1', date=_plan.V[n]['date'], ig=c[0], tt=c[1], tags=c[2]) for n, c in _CAP.items()}
