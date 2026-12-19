"""Assemble only the two verified Windows binaries using the shared runtime."""
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import zipfile
import requests

repo='qwertykk123/ScreenLingo'
assert os.environ['GITHUB_REPOSITORY']==repo
api=f'https://api.github.com/repos/{repo}'
token=os.environ['GH_TOKEN']
headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json'}
tag='v2.10.79'
name='ScreenLingo-2.10.79-Portable'
portable=Path(name+'.zip')
setup=Path('ScreenLingo-Setup-2.10.79.exe')
checks=Path('SHA256SUMS.txt')
meta=json.loads(Path('release-input.json').read_text())
expected=meta['files']

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def get(path):
    r=requests.get(api+path,headers=headers,timeout=45)
    r.raise_for_status()
    return r.json()

def assemble():
    bundle=Path('release-data.zip')
    with bundle.open('wb') as f:
        for i,part in enumerate(meta['chunks']):
            for attempt in range(3):
                try:
                    blob=get('/git/blobs/'+part)
                    data=base64.b64decode(blob['content'])
                    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==part
                    break
                except (requests.RequestException,AssertionError):
                    if attempt==2:raise
                    time.sleep(2)
            f.write(data)
    assert sha(bundle)==meta['sha256']
    print('Verified binary data',bundle.stat().st_size,flush=True)
    runtime=Path('runtime.zip')
    subprocess.run(['curl.exe','-fsSL','--retry','3','-o',str(runtime),'https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.65/ScreenLingo-2.10.65-Portable.zip'],check=True)
    assert sha(runtime)=='2ede83f2bab5f5b3ccec32fc9cc11b87840dea95a006d07c7cdc94500a4fe904'
    with zipfile.ZipFile(runtime) as src,zipfile.ZipFile(bundle) as delta:
        manifest=json.loads(delta.read('files.json'))
        with zipfile.ZipFile(portable,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as out:
            for rel,digest,common in manifest:
                data=src.read('ScreenLingo-2.10.65-Portable/'+rel) if common else delta.read('files/'+rel)
                assert hashlib.sha256(data).hexdigest()==digest
                out.writestr(zipfile.ZipInfo(name+'/'+rel,(2026,12,19,0,0,0)),data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=2)
        assert sha(portable)==expected[portable.name],sha(portable)
        with setup.open('wb') as stream,portable.open('rb') as z:
            stream.write(delta.read('installer-head.bin'))
            shutil.copyfileobj(z,stream,1024*1024)
            stream.write(delta.read('installer-tail.bin'))
        assert sha(setup)==expected[setup.name],sha(setup)
    with zipfile.ZipFile(portable) as z:
        assert z.read(name+'/VERSION').strip()==b'2.10.79'
        assert z.testzip() is None
    checks.write_bytes(''.join(expected[f.name]+'  '+f.name+'\n' for f in (portable,setup)).encode())
    print('Verified portable archive and embedded installer',checks.read_text(),flush=True)

def publish():
    assert get('/releases/latest')['tag_name']=='v2.10.65'
    assert get('/git/ref/heads/main')['object']['sha']==meta['previous']
    assert requests.get(api+'/releases/tags/'+tag,headers=headers,timeout=30).status_code==404
    assert all(r.get('tag_name')!=tag for r in get('/releases?per_page=100'))
    files=[setup,portable,checks]
    assert all(sha(f)==expected[f.name] for f in files)
    payload={'tag_name':tag,'target_commitish':meta['target'],'name':'ScreenLingo 2.10.79 · Windows x64 · Setup и Portable',
             'body':Path('notes.md').read_text(encoding='utf8'),'draft':True,'prerelease':False}
    res=requests.post(api+'/releases',headers=headers,json=payload,timeout=40)
    res.raise_for_status()
    draft=res.json()
    assert draft['draft'] and not draft['prerelease']
    path='/releases/'+str(draft['id'])
    print('Draft',draft['id'],flush=True)
    upload=draft['upload_url'].split('{')[0]
    assert upload.startswith('https://uploads.github.com/repos/'+repo+'/releases/')
    for f in files:
        with f.open('rb') as data:
            result=requests.post(upload,params={'name':f.name},headers={**headers,'Content-Type':'application/octet-stream'},data=data,timeout=(20,500))
        result.raise_for_status()
        print('Uploaded',f.name,result.json()['size'],flush=True)
    info=get(path)
    assert info['draft'] and info['tag_name']==tag
    assert {a['name'] for a in info['assets']}==set(expected)
    for item in info['assets']:
        assert item['state']=='uploaded' and item['size']==Path(item['name']).stat().st_size
        assert item['digest']=='sha256:'+expected[item['name']]
    assert get('/releases/latest')['tag_name']=='v2.10.65'
    published=requests.patch(api+path,headers=headers,json={'draft':False,'prerelease':False,'make_latest':'true'},timeout=60)
    published.raise_for_status()
    release=published.json()
    assert not release['draft'] and not release['prerelease'] and release['tag_name']==tag
    print('Released',release['html_url'],flush=True)
    for item in release['assets']:
        url='https://github.com/'+repo+'/releases/download/'+tag+'/'+item['name']
        assert item['browser_download_url']==url
        file=Path('verify-'+item['name'])
        subprocess.run(['curl.exe','-fsSL','--retry','4','--retry-all-errors','-o',str(file),url],check=True)
        assert sha(file)==expected[item['name']]
        print('Verified public download',item['name'],sha(file),flush=True)

if sys.argv[1]=='assemble':
    assemble()
elif sys.argv[1]=='publish':
    publish()
