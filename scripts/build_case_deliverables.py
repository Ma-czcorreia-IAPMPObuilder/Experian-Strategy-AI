#!/usr/bin/env python3
"""Generate versioned Experian Strategy AI case deliverables from repo sources."""
from pathlib import Path
import hashlib, json, re, shutil, subprocess, zipfile
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/"dist"
NAVY,CARD,CARD2="180F2E","2A1B4A","34245B"
MAGENTA,CYAN,PURPLE,GREEN,WHITE,MUTED="E23DB5","36D9EA","8B45D6","55D6A0","FFFFFF","C9C0D9"
FONT="Arial"

def rgb(v): return RGBColor.from_string(v)

def add_text(slide,text,x,y,w,h,size=13,shade=WHITE,bold=False,align=PP_ALIGN.LEFT):
    sh=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=sh.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=Inches(.06); tf.margin_right=Inches(.05); tf.margin_top=Inches(.03); tf.margin_bottom=Inches(.03)
    tf.vertical_anchor=MSO_ANCHOR.TOP
    p=tf.paragraphs[0]; p.alignment=align; p.space_after=Pt(2)
    r=p.add_run(); r.text=str(text); r.font.name=FONT; r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=rgb(shade)
    return sh

def set_bg(slide):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb=rgb(NAVY)
    rail=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,Inches(.08),Inches(7.5))
    rail.fill.solid(); rail.fill.fore_color.rgb=rgb(MAGENTA); rail.line.fill.background()

def card(slide,x,y,w,h,title,body,accent=MAGENTA,body_size=11):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb=rgb(CARD); sh.line.color.rgb=rgb("65488D")
    rail=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x+.04),Inches(y+.12),Inches(.045),Inches(h-.24))
    rail.fill.solid(); rail.fill.fore_color.rgb=rgb(accent); rail.line.fill.background()
    add_text(slide,title.upper(),x+.18,y+.12,w-.32,.25,10,accent,True)
    if body: add_text(slide,body,x+.18,y+.46,w-.32,h-.54,body_size,WHITE)
    return sh

def to_png(rel):
    src=ROOT/rel
    if not src.exists(): return None
    if src.suffix.lower()==".png": return src
    dst=DIST/"asset_cache"/(src.stem+".png"); dst.parent.mkdir(parents=True,exist_ok=True)
    Image.open(src).convert("RGBA").save(dst)
    return dst

def brand(slide,logo):
    if logo and logo.exists(): slide.shapes.add_picture(str(logo),Inches(.42),Inches(.22),width=Inches(.42),height=Inches(.42))
    add_text(slide,"SERASA EXPERIAN",.92,.23,1.6,.16,8,WHITE,True)
    add_text(slide,"EXPERIAN STRATEGY AI",.92,.43,2.6,.18,9,CYAN,True)

def footer(slide,n):
    add_text(slide,"CASE TÉCNICO · PM TECH SPECIALIST IA · DADOS SINTÉTICOS · HITL",.48,7.18,8.5,.15,7,MUTED)
    add_text(slide,f"{n:02d}",12.75,7.14,.28,.18,8,CYAN,True,PP_ALIGN.RIGHT)

def make_onepage(out,assets):
    p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
    s=p.slides.add_slide(p.slide_layouts[6]); set_bg(s); brand(s,assets.get("logo"))
    add_text(s,"CASE TÉCNICO · PM TECH SPECIALIST IA · PRODUTO PME",.55,.92,7.5,.22,9,MAGENTA,True)
    add_text(s,"Experian Strategy AI",.55,1.22,7.5,.62,30,WHITE,True)
    add_text(s,"Da carteira à decisão, com X. Prioriza recebíveis, simula cenários e prepara ações; a pessoa responsável revisa, ajusta ou rejeita.",.58,1.91,7.4,.55,14,MUTED)
    if assets.get("avatar2d"): s.shapes.add_picture(str(assets["avatar2d"]),Inches(8.75),Inches(1.04),height=Inches(1.48))
    if assets.get("avatar3d"): s.shapes.add_picture(str(assets["avatar3d"]),Inches(10.88),Inches(1.04),height=Inches(1.48))
    for i,(v,label) in enumerate([("24","PMEs SINTÉTICAS"),("18","TÍTULOS VENCIDOS"),("6","TÍTULOS A VENCER"),("0","AÇÕES EXTERNAS")]):
        x=.55+i*3.12
        sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(2.68),Inches(2.85),Inches(.55))
        sh.fill.solid(); sh.fill.fore_color.rgb=rgb(CARD2); sh.line.color.rgb=rgb("5E4381")
        add_text(s,v,x+.12,2.77,.4,.28,20,CYAN if i%2==0 else MAGENTA,True,PP_ALIGN.CENTER)
        add_text(s,label,x+.58,2.84,2.15,.18,8,WHITE,True)
    card(s,.55,3.45,3.93,1.18,"A dor","Atrasos têm causas distintas: aceite, glosa, sazonalidade, repasse, contestação e vencimento futuro.",MAGENTA,10)
    card(s,4.7,3.45,3.93,1.18,"A solução","Uma base sintética única conecta contexto, caixa, recebíveis, risco, estratégia e plano.",CYAN,10)
    card(s,8.85,3.45,3.93,1.18,"O controle","HITL obrigatório. Sem envio de mensagem, pagamento, contratação ou alteração externa.",GREEN,10)
    add_text(s,"JORNADA DO USUÁRIO COM X — DO PEDIDO À DECISÃO",.55,4.88,12,.22,10,MAGENTA,True)
    steps=[("01 · OUVINDO","Captura intenção por texto ou voz.",CYAN),("02 · ANALISANDO","Consulta carteira sintética e contexto.",PURPLE),("03 · ORQUESTRANDO","Executa ferramentas no backend.",MAGENTA),("04 · RECOMENDANDO","Explica cenário e prepara plano.",CYAN),("05 · SEGURO / HITL","Aguarda revisão; sem ação externa.",GREEN)]
    for i,(t,b,c) in enumerate(steps):
        x=.55+i*2.55; card(s,x,5.25,2.34,1.12,t,b,c,8.7)
        if i<4: add_text(s,"›",x+2.36,5.67,.16,.25,18,MAGENTA,True,PP_ALIGN.CENTER)
    add_text(s,"Produção anterior: experian-strategy-ai.vercel.app | Branch de 24 PMEs e benchmark em Preview/revisão.",.56,6.62,12,.2,8,WHITE,True)
    add_text(s,"R$ 291,9 mil vencidos · R$ 60,5 mil a vencer · dados sintéticos · sem bases privadas · 92/100 é autoavaliação, não nota oficial.",.56,6.91,12,.16,7,MUTED)
    p.save(out)

def extract_slides(md):
    matches=list(re.finditer(r"(?m)^##\s+(\d+)\.\s+(.+)$",md))
    out=[]
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else len(md)
        out.append((int(m.group(1)),m.group(2).strip(),md[m.end():end].strip()))
    return out

def make_pitch(out,assets):
    md=(ROOT/"docs/case/04_pitch_8_slides.md").read_text(encoding="utf-8")
    sections=extract_slides(md)
    if len(sections)!=8: raise RuntimeError(f"Pitch precisa ter 8 seções; foram encontradas {len(sections)}")
    p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
    for n,title,body in sections:
        s=p.slides.add_slide(p.slide_layouts[6]); set_bg(s); brand(s,assets.get("logo"))
        add_text(s,f"{n:02d} · CASE PM TECH SPECIALIST IA",.55,.88,8,.22,9,MAGENTA,True)
        add_text(s,title,.55,1.2,12,.6,25,WHITE,True)
        paragraphs=[re.sub(r"[*#]","",x.strip()) for x in re.split(r"\n\s*\n",body) if x.strip()]
        if n==1:
            if assets.get("avatar2d"): s.shapes.add_picture(str(assets["avatar2d"]),Inches(8.3),Inches(1.85),height=Inches(2.1))
            if assets.get("avatar3d"): s.shapes.add_picture(str(assets["avatar3d"]),Inches(10.4),Inches(1.85),height=Inches(2.1))
        if n==4 and assets.get("journey"):
            s.shapes.add_picture(str(assets["journey"]),Inches(.65),Inches(2.0),width=Inches(12.0),height=Inches(3.9))
        else:
            pos=[(.65,2.08,5.85,1.55),(6.78,2.08,5.85,1.55),(.65,3.95,5.85,1.55),(6.78,3.95,5.85,1.55)]
            for i,txt in enumerate(paragraphs[:4]):
                txt=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",r"\1",txt).replace("  "," ")
                if len(txt)>430: txt=txt[:427].rsplit(" ",1)[0]+"…"
                x,y,w,h=pos[i]; card(s,x,y,w,h,f"PONTO {i+1}",txt,[CYAN,MAGENTA,GREEN,PURPLE][i],10.5)
        add_text(s,"Dados sintéticos · HITL obrigatório · sem side effects externos",.62,6.48,11,.2,8,MUTED)
        footer(s,n)
    p.save(out)

def copy_filtered(source, destination):
    """Copy source material while excluding local environments and secrets."""
    ignored = shutil.ignore_patterns(".git", ".venv", "__pycache__", "*.pyc", ".env", ".env.*.local", "node_modules", "dist")
    if source.is_dir():
        shutil.copytree(source, destination, dirs_exist_ok=True, ignore=ignored)
    elif source.is_file():
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def main():
    DIST.mkdir(exist_ok=True)
    package=DIST/"Experian_Strategy_AI_Entregaveis"
    if package.exists(): shutil.rmtree(package)
    for folder in ["apresentacao","documentacao","referencias_visuais","fonte","dados","midia"]:
        (package/folder).mkdir(parents=True)
    assets={"logo":to_png("assets/serasa-symbol.webp") or to_png("assets/serasa-symbol.png"),
            "avatar2d":to_png("assets/avatar_x/Avatar_X_2D_Principal.png"),
            "avatar3d":to_png("assets/avatar_x/Avatar_X_3D_Principal.png"),
            "journey":to_png("assets/Jornada_Avatar_X_5_Estados.png")}
    one=package/"apresentacao/One_Page_Executivo_Experian_Strategy_AI.pptx"
    pitch=package/"apresentacao/Pitch_Experian_Strategy_AI_8_Slides.pptx"
    make_onepage(one,assets)
    make_pitch(pitch,assets)

    # Human-readable product/case documentation and market benchmark.
    for rel in ["README.md","CHANGELOG.md","STATUS_E_VALIDACAO.md","docs/case","docs/product","docs/benchmark","docs/gtm","docs/support","docs/management","docs/commercial"]:
        src=ROOT/rel
        if src.exists():
            dst=package/"documentacao"/Path(rel).name
            copy_filtered(src,dst)

    # Source code needed to run and inspect the demonstrator.
    for rel in ["index.html","server.py","vercel.json","requirements.txt","api","assets","data","tests","scripts"," .github/workflows/case-deliverables.yml"]:
        clean=rel.strip()
        src=ROOT/clean
        if src.exists():
            dst=package/"fonte"/Path(clean).name
            copy_filtered(src,dst)

    # Keep an attachments folder available for supplied pitch/video assets when checked into docs/case/media.
    media_src=ROOT/"docs/case/media"
    if media_src.exists():
        copy_filtered(media_src,package/"midia")

    # Keep the canonical dataset visible as a separately inspectable data deliverable.
    dataset=ROOT/"data/demo_portfolio.json"
    if dataset.exists():
        shutil.copy2(dataset,package/"dados/demo_portfolio.json")

    for rel,name in [("assets/avatar_x/Avatar_X_2D_Principal.png","Avatar_X_2D_Principal.png"),
                     ("assets/avatar_x/Avatar_X_3D_Principal.png","Avatar_X_3D_Principal.png"),
                     ("assets/Jornada_Avatar_X_5_Estados.png","Jornada_Avatar_X_5_Estados.png")]:
        src=ROOT/rel
        if src.exists(): shutil.copy2(src,package/"referencias_visuais"/name)

    (package/"README_DO_PACOTE.md").write_text(
        "# Pacote de Entregáveis — Experian Strategy AI\n\n"
        "Conteúdo: apresentações editáveis e PDFs; documentos do case, produto, benchmark, escala e governança; framework Gestão & Performance; plano comercial, billing, MLOps/LLMOps; mapa de entregáveis; código-fonte seguro; testes; workflow de CI; dataset canônico de 24 PMEs sintéticas; avatares e referências visuais. Arquivos em docs/case/media são copiados para midia/.\n\n"
        "## Execução local\n"
        "Consulte fonte/README.md. O aplicativo é Python serverless + frontend web. Não copie .env real ou segredos para este pacote. Configure variáveis privadas no ambiente local/Vercel.\n\n"
        "## Dataset demonstrativo\n"
        "dados/demo_portfolio.json contém 24 PMEs fictícias, sem documentos ou contatos. 18 recebíveis estão vencidos (R$ 291.900) e 6 a vencer (R$ 60.500). Caixa agregado é uma premissa sintética separada.\n\n"
        "## Limites\n"
        "Nenhum dado privado Serasa é consultado. CSV adicional é local e separado. ERP PME Demo é simulado. Não há envio de comunicação, pagamento, contratação ou alteração cadastral. Benchmark usa material público dos próprios fornecedores; não é teste comparativo prático. A autoavaliação 92/100 não é nota oficial nem garantia.\n\n"
        "Produção anterior: https://experian-strategy-ai.vercel.app/ . A versão deste pacote deve ser validada em Preview e aprovada antes de promoção para produção.\n",
        encoding="utf-8"
    )

    try:
        subprocess.run(["libreoffice","--headless","--convert-to","pdf","--outdir",str(package/"apresentacao"),str(one),str(pitch)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    except Exception as exc:
        (package/"apresentacao/CONVERSAO_PDF_PENDENTE.txt").write_text(str(exc),encoding="utf-8")

    entries=[]
    for file in sorted(package.rglob("*")):
        if file.is_file() and file.name!="MANIFEST.json":
            data=file.read_bytes()
            entries.append({"path":str(file.relative_to(package)),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
    (package/"MANIFEST.json").write_text(json.dumps({"files":entries},ensure_ascii=False,indent=2),encoding="utf-8")

    zip_path=DIST/"Experian_Strategy_AI_Pacote_Completo.zip"
    if zip_path.exists(): zip_path.unlink()
    with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED) as archive:
        for file in package.rglob("*"):
            if file.is_file(): archive.write(file,file.relative_to(DIST))
    print(f"Package created: {zip_path} ({len(entries)} files)")


if __name__=="__main__": main()
