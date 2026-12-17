#!/usr/bin/env python3
"""Typeset a Home in Glyphs collection card and an exact detail crop (Pillow)."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

RES = Image.Resampling.LANCZOS
PALETTE = {"paper": "#f0efe9", "ink": "#20292b", "quiet": "#4b5758", "rule": "#aab1ac"}

def face(path, index, px):
    return ImageFont.truetype(path, px, index=index)

def fit_font(d, text, path, index, start, width, end=24):
    for px in range(start, end - 1, -2):
        f = face(path, index, px)
        if d.textlength(text, font=f) <= width:
            return f
    raise ValueError(f"Text too long to fit: {text}")

def contain(im, box):
    return ImageOps.contain(im, box, RES)

def photo(img, box, *, detail=None):
    if detail:
        x, y, w, h = detail
        if not(0 <= x < 1 and 0 <= y < 1 and w > 0 and h > 0 and x+w <= 1 and y+h <= 1):
            raise ValueError("crop must be normalized X Y W H within the original frame")
        co = (round(x*img.width),round(y*img.height),round((x+w)*img.width),round((y+h)*img.height))
        if co[2]-co[0] < 120 or co[3]-co[1] < 120:
            raise ValueError("crop too small for a genuine detail")
        img = img.crop(co)
    return contain(img, box)

def build(img, args, *, detail=False):
    W,H = 1200,1600
    out=Image.new("RGB",(W,H),PALETTE["paper"])
    d=ImageDraw.Draw(out)
    ink,quiet,rule=(PALETTE[k] for k in ("ink","quiet","rule"))
    x=72
    d.text((x,70),"家在字里",font=face(args.sans,args.sans_index,25),fill=quiet)
    d.text((1128,72),f"藏品 {args.number:02d}  /  {'02  局部' if detail else '01  全貌'}",anchor="ra",font=face(args.sans,args.sans_index,23),fill=quiet)
    d.line((x,119,1128,119),fill=rule,width=1)
    title=args.title
    d.text((x,141),title,fill=ink,font=fit_font(d,title,args.serif,args.serif_index,67,1056))
    panel=photo(img,(1056,1158),detail=args.crop if detail else None)
    out.paste(panel,((W-panel.width)//2,244+(1158-panel.height)//2))
    d=ImageDraw.Draw(out)
    d.line((x,1432,1128,1432),fill=rule,width=1)
    text=args.caption if detail else "先看见姓氏。凑近，再看它是怎么长出来的。"
    d.text((x,1460),text,font=fit_font(d,text,args.sans,args.sans_index,30,1056),fill=ink)
    d.text((x,1520),"HOME IN GLYPHS  /  AI 微缩摄影风格作品",font=face(args.sans,args.sans_index,19),fill=quiet)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path,help="No-type original portrait art")
    p.add_argument("out",type=Path,help="Output directory; unique numbered filenames")
    p.add_argument("--number",type=int,required=True)
    p.add_argument("--title",required=True,help="Example: 康 · 唐县")
    p.add_argument("--caption",required=True,help="Short description of the actual visible detail")
    p.add_argument("--crop",type=float,nargs=4,metavar=("X","Y","W","H"),required=True)
    p.add_argument("--serif",required=True,help="Path of a Chinese serif font licensed for use")
    p.add_argument("--sans",required=True,help="Path of a Chinese sans font licensed for use")
    p.add_argument("--serif-index",type=int,default=0,help="Face index for TTC files")
    p.add_argument("--sans-index",type=int,default=0)
    a=p.parse_args()
    if a.number<1 or a.number>99: p.error("number must be 1–99")
    a.out.mkdir(parents=True,exist_ok=True)
    with Image.open(a.source) as f:
        im=ImageOps.exif_transpose(f).convert("RGB")
    if im.height*3!=im.width*4: p.error("use a genuine 3:4 source, not a stretched image")
    fronts=[build(im,a),build(im,a,detail=True)]
    for name,f in zip(["overview","detail"],fronts):
        f.save(a.out / f"{a.number:02d}-{name}.jpg",quality=91,optimize=True,subsampling=0)
    pair=Image.new("RGB",(1344,912),"#e3e6e1")
    for k,f in enumerate(fronts):
        pair.paste(f.resize((624,832),RES),(40+k*640,40))
    pair.save(a.out / f"{a.number:02d}-pair.jpg",quality=89,optimize=True,subsampling=0)

if __name__=="__main__": main()
