"""Vistas explodidas e passos de montagem. Uso: passos.py built pasta nome..."""
import sys,os
from diag import run
def up(z,*p): return [[q,[0,0,z]] for q in p]
C0=['casa_base']; C1=C0+['casa_grama']; C2=C1+['casa_piso','casa_piscina']; C3=C2+['casa_porta','casa_terreo']; C4=C3+['arvore_6','arvore_4','arbusto']
SUPV=['casa_vidro_b[1]','casa_vidro_b[2]','casa_vidro_c','casa_vidro_d[3]','casa_vidro_d[4]','casa_vidro_d[5]','casa_vidro_d[6]','casa_vidro_d[7]','casa_guarda']
TERV=['casa_vidro_a','casa_vidro_b[0]','casa_vidro_d[0]','casa_vidro_d[1]','casa_vidro_d[2]']
SUP=['casa_superior','casa_painel','casa_pergolado']; PLACA=lambda m:[m+'_placa',m+'_letras',m+'_marca']
C5=C4+TERV+['casa_agua','casa_carro','carro','pessoa']; T1=['torre_base','torre_grama','torre_calcada']; T2=T1+['torre_embasamento','torre_vitrine','torre_piscina']; T3=T2+['torre_corpo','torre_filete']; T4=T3+['arvore_3','arbusto']
TV=['torre_vidro_1','torre_vidro_frente']; M1=['morro_base','morro_terreno']; M2=M1+['morro_avenida','morro_rua','morro_lago']; M3=M2+['morro_quadra']
P={
 'casa_x':('casa',[900,1240],dict(hide=['arvore','arbusto','pessoa','carro'],shadow=False,explode=[["casa_cobertura",[0,0,205]],["casa_superior",[0,0,120]],["casa_painel",[0,-45,120]],["casa_pergolado",[30,0,165]],["casa_guarda",[25,0,120]],["casa_vidro_c",[0,0,165]],["casa_terreo",[0,0,48]],["casa_porta",[0,-40,48]],["casa_piso",[0,0,20]],["casa_piscina",[0,0,12]],["casa_agua",[0,0,34]],["casa_vidro_a",[0,-30,48]],["casa_vidro_b[0]",[0,30,48]],["casa_vidro_b[1]",[0,30,120]],["casa_vidro_b[2]",[0,30,120]]]+[[f"casa_vidro_d[{i}]",[0,-30,48]] for i in(0,)]+[[f"casa_vidro_d[{i}]",[0,0,95]] for i in(1,2)]+[[f"casa_vidro_d[{i}]",[0,0,167]] for i in range(3,8)]+[["casa_placa",[0,-26,0]],["casa_letras",[0,-26,0]],["casa_marca",[0,-26,0]],["casa_grama",[0,0,8]]])),
 'torre_x':('torre',[900,1240],dict(hide=['arvore','arbusto','pessoa'],shadow=False,explode=[["torre_tampa",[0,0,215]],["torre_vidro",[0,0,185]],["torre_corpo",[0,0,75]],["torre_filete",[0,-48,75]],["torre_agua",[0,0,62]],["torre_piscina",[0,0,48]],["torre_embasamento",[0,0,36]],["torre_vitrine",[0,-34,12]],["torre_calcada",[0,-14,10]],["torre_grama",[0,0,10]],["torre_placa",[0,-26,0]],["torre_letras",[0,-26,0]],["torre_marca",[0,-26,0]]])),
 'morro_x':('morro',[900,1240],dict(shadow=False,angle=[-32,34],explode=[["mata",[0,0,120]],["morro_quadra",[0,0,84]],["morro_rua",[0,0,56]],["morro_avenida",[24,0,56]],["morro_agua",[0,-20,76]],["morro_lago",[0,-20,52]],["morro_terreno",[0,0,24]],["morro_placa",[0,-26,0]],["morro_letras",[0,-26,0]],["morro_marca",[0,-26,0]]])),
 'c1':('casa',0,dict(show=C1,ghost=['casa_grama'],explode=up(26,'casa_grama'))),
 'c2':('casa',0,dict(show=C2,ghost=['casa_piso','casa_piscina'],explode=up(30,'casa_piso')+up(16,'casa_piscina'))),
 'c3':('casa',0,dict(show=C3,ghost=['casa_porta','casa_terreo'],explode=up(42,'casa_terreo')+[['casa_porta',[0,-28,42]]])),
 'c4':('casa',0,dict(show=C4,ghost=['arvore_6','arvore_4','arbusto'],explode=up(26,'arvore_6','arvore_4')+up(14,'arbusto'))),
 'c5':('casa',0,dict(show=SUP,ghost=['casa_painel','casa_pergolado'],explode=[['casa_painel',[0,-34,0]],['casa_pergolado',[0,0,34]]])),
 'c6':('casa',0,dict(show=SUP+SUPV,ghost=SUPV,explode=up(34,*SUPV))),
 'c7':('casa',0,dict(show=C3+TERV+['casa_agua'],ghost=TERV+['casa_agua'],explode=up(36,*TERV)+up(18,'casa_agua'))),
 'c7b':('casa',0,dict(show=C3+TERV+['arvore_6','arvore_4','arbusto','casa_agua','carro','pessoa[0]','pessoa[1]'],ghost=['carro','pessoa'],explode=[['carro',[0,-34,0]]]+[[f'pessoa[{i}]',[0,0,14]] for i in range(3)])),
 'c8':('casa',0,dict(show=C5+SUP+SUPV+['casa_cobertura'],ghost=SUP+SUPV+['casa_cobertura'],explode=up(38,*SUP,*SUPV,'pessoa[2]')+up(82,'casa_cobertura'))),
 'c9':('casa',0,dict(show=C5+SUP+SUPV+['casa_cobertura']+PLACA('casa'),ghost=PLACA('casa'),explode=[[p,[0,-14,16]] for p in PLACA('casa')])),
 't1':('torre',0,dict(show=T1,ghost=['torre_grama','torre_calcada'],explode=up(24,'torre_grama')+[['torre_calcada',[0,-12,24]]])),
 't2':('torre',0,dict(show=['torre_embasamento','torre_vitrine'],ghost=['torre_vitrine'],angle=[-32,-24],shadow=False,explode=up(-24,'torre_vitrine'))),
 't3':('torre',0,dict(show=T2,ghost=['torre_embasamento','torre_piscina'],explode=up(30,'torre_embasamento','torre_vitrine')+up(46,'torre_piscina'))),
 't4':('torre',0,dict(show=['torre_corpo','torre_filete'],ghost=['torre_filete'],explode=[['torre_filete',[0,-42,0]]])),
 't5':('torre',0,dict(show=T3,ghost=['torre_corpo','torre_filete'],explode=up(46,'torre_corpo','torre_filete'))),
 't6':('torre',0,dict(show=T4,ghost=['arvore_3','arbusto'],explode=up(16,'arvore_3','arbusto'))),
 't6b':('torre',0,dict(show=T4+['pessoa_200'],ghost=['pessoa_200'],explode=[[f'pessoa_200[{i}]',[0,-4,12]] for i in range(4)],box=[-75,-75,0,75,75,60])),
 't7':('torre',0,dict(show=T3+TV,ghost=TV,explode=up(110,*TV))),
 't8':('torre',0,dict(show=T3+TV+['torre_tampa','torre_agua'],ghost=['torre_tampa','torre_agua'],explode=up(30,'torre_tampa')+up(24,'torre_agua'))),
 't9':('torre',0,dict(show=T4+TV+['torre_tampa','torre_agua','pessoa_200']+PLACA('torre'),ghost=PLACA('torre'),explode=[[p,[0,-14,16]] for p in PLACA('torre')],box=[-75,-90,0,75,75,60])),
 'm1':('morro',0,dict(show=M1,ghost=['morro_terreno'],explode=up(30,'morro_terreno'))),
 'm2':('morro',0,dict(show=M2,ghost=['morro_avenida','morro_rua','morro_lago'],explode=up(24,'morro_avenida','morro_rua','morro_lago'))),
 'm3':('morro',0,dict(show=M3,ghost=['morro_quadra'],explode=up(26,'morro_quadra'))),
 'm4':('morro',0,dict(show=M3+['mata'],ghost=['mata'],explode=up(14,'mata'))),
 'm5':('morro',0,dict(show=M3+['mata','morro_agua'],ghost=['morro_agua'],explode=up(24,'morro_agua'))),
 'm6':('morro',0,dict(show=M3+['mata','morro_agua']+PLACA('morro'),ghost=PLACA('morro'),explode=[[p,[0,-14,16]] for p in PLACA('morro')])),
}
if __name__=='__main__':
    built,pasta=sys.argv[1:3]; os.makedirs(pasta,exist_ok=True)
    for n in sys.argv[3:]:
        m,r,k=P[n]; run(built,f'{pasta}/{n}.png',m,r or [1000,740],samples=int(os.environ.get('AM','20')),**dict(k))
