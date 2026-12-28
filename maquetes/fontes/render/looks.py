"""Regras de material por peca, comuns a todas as imagens."""
LOOK=[
 ['_base',dict(grain=.16,rough=.6)],['_painel',dict(grain=.18)],['_porta',dict(grain=.18)],['_pergolado',dict(grain=.18)],['_filete',dict(grain=.18)],
 ['arvore_',dict(kind='tree',color='#7f9a55',sink=5)],['arbusto',dict(kind='tree',color='#7a9450',shape='round',wide=1.25)],['mata',dict(kind='tree',color='#6f8a48',wide=1.15)],
 ['casa_grama',dict(kind='grass',color='#8fa765',height=1.1,density=5,limit=150000)],['torre_grama',dict(kind='grass',color='#8fa765',height=.9,density=6,limit=90000)],
 ['_vidro',dict(kind='glass',color='#7fa9b8',opacity=.5)],['_vitrine',dict(kind='glass',color='#7fa9b8',opacity=.5)],['_guarda',dict(kind='glass',color='#cfe3e8',opacity=.25)],['_agua',dict(kind='glass',color='#cfe9ee',opacity=.35)],
]
MODEL={'casa':['casa_','arvore_6','arvore_4','arbusto'],'torre':['torre_','arvore_3'],'morro':['morro_','mata']}
