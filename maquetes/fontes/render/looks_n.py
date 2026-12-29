"""Regras de material por peca, comuns a todas as imagens."""
LOOK=[
 ['_base',dict(grain=.16,rough=.6)],['_painel',dict(grain=.18)],['_porta',dict(grain=.18)],['_pergolado',dict(grain=.18)],['_filete',dict(grain=.18)],
 ['arvore_',dict(kind='tree',color='#7f9a55',sink=5)],['arbusto',dict(kind='tree',color='#7a9450',shape='round',wide=1.25)],['cond_arvore_rua',dict(kind='tree',color='#7c9652',sink=6,wide=1.12)],['cond_arvore_jardim',dict(kind='tree',color='#7f9a55',sink=5.5,wide=1.05)],
 ['casa_grama',dict(kind='grass',color='#8fa765',height=1.1,density=5,limit=150000)],['torre_grama',dict(kind='grass',color='#8fa765',height=.9,density=6,limit=90000)],
 ['cond_grama',dict(kind='grass',color='#8fa765',height=.55,density=16,limit=190000)],['cond_sebe',dict(kind='hedge',color='#6f8a48')],['cond_areia',dict(rough=.95,bump=.12)],
 ['_superior',dict(rough=.58)],['cond_casa1_superior',dict(grain=.18)],['cond_casa5_superior',dict(grain=.18)],['_portao',dict(grain=.18)],['_colunata',dict(grain=.18)],['_marquise',dict(grain=.18)],
 ['_vidro',dict(kind='glass',color='#7fa9b8',opacity=.5)],['_vitrine',dict(kind='glass',color='#7fa9b8',opacity=.5)],['_guarda',dict(kind='glass',color='#cfe3e8',opacity=.25)],['_agua',dict(kind='glass',color='#cfe9ee',opacity=.35)],
]
LOOK+=[['_grama',dict(color='#8f9f70')],['arvore_',dict(color='#7f9160')],['arbusto',dict(color='#7a8c58')],['cond_sebe',dict(color='#6f8250')],['cond_guarda_sol',dict(kind='plastic',color='#f2eee6',rough=.55)],['pessoa',dict(color='#ece7dd',rough=.7)]]
MODEL={'casa':['casa_','arvore_6','arvore_4','arbusto'],'torre':['torre_','arvore_3'],'cond':['cond_']}
