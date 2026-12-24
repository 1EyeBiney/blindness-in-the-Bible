"""selected/ clips made from the takes and edits in Brian's saved workspace, so they match the mix."""
import io,re,os,subprocess,shutil,json,collections,sys
proj,rpp=sys.argv[1],sys.argv[2]; pd=f'renders/{proj}'
t=io.open(f'{pd}/{rpp}',encoding='utf-8',errors='replace').read()
voc=[tr for tr in t.split('<TRACK')[1:] if re.search(r'NAME "?vocal',tr)][0]
pieces=collections.OrderedDict()
for i in voc.split('<ITEM')[1:]:
    f=re.search(r'FILE "([^"]+)"',i).group(1)
    if not re.match(r'^[A-Za-z]:',f): f=os.path.join(pd,f)
    assert os.path.exists(f),f
    pr=re.search(r'PLAYRATE (\S+) (\S+)',i)
    d=dict(pos=float(re.search(r'POSITION (\S+)',i).group(1)),len=float(re.search(r'LENGTH (\S+)',i).group(1)),soffs=float(re.search(r'SOFFS (\S+)',i).group(1)),file=f,rate=float(pr.group(1)) if pr else 1.0,keep_pitch=pr.group(2) if pr else '1',mute=re.search(r'MUTE (\S+)',i).group(1))
    assert d['mute']=='0',f
    pieces.setdefault(os.path.basename(f)[:3],[]).append(d)
sel=f'selected/{proj}/section_1'; os.makedirs(sel,exist_ok=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
truth={}
for sid,ps in pieces.items():
    ps.sort(key=lambda d:d['pos'])
    who=re.match(r'\d{3}_([a-z]+)_take',os.path.basename(ps[0]['file'])).group(1)
    out=f'{sel}/{sid}_{who}.mp3'
    src=ps[0]['file']; full=dur(src)
    assert all(p['file']==src for p in ps),sid
    truth[sid]=(ps[0]['pos'],ps[-1]['pos']+ps[-1]['len'])
    if len(ps)==1 and abs(ps[0]['soffs'])<0.01 and abs(ps[0]['len']-full)<0.06 and ps[0]['rate']==1.0:
        shutil.copy2(src,out); continue
    parts=[];filt=[];n=0;end=None
    for p in ps:
        if end is not None:
            filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{p['pos']-end:.4f}[s{n}]"); parts.append(f'[s{n}]')
        speed=f",asetrate={44100*p['rate']:.3f},aresample=44100" if p['rate']!=1.0 else ''
        filt.append(f"[0:a]atrim={p['soffs']:.4f}:{p['soffs']+p['len']*p['rate']:.4f},asetpts=PTS-STARTPTS,aresample=44100{speed},aformat=sample_rates=44100:channel_layouts=mono[p{n}]"); parts.append(f'[p{n}]')
        end=p['pos']+p['len']; n+=1
    fc=';'.join(filt)+';'+''.join(parts)+f'concat=n={len(parts)}:v=0:a=1[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',fc,'-map','[o]','-b:a','192k',out],check=True)
    print(sid,who,'pieces (start in clip, length, speed)',[(round(p['soffs'],2),round(p['len'],2),round(p['rate'],4)) for p in ps],'clip',round(full,2),'rebuilt',round(dur(out),2),'span in mix',round(truth[sid][1]-truth[sid][0],2))
json.dump(truth,open(f'{pd}/rpp_positions.json','w'))
print(len(os.listdir(sel)),'selected files; take used for 023:',os.path.basename(pieces['023'][0]['file']))
