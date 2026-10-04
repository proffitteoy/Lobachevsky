"""Lossless loader for the published exact rational path certificate.
Only storage is split; the reconstructed original JSON byte hash is verified.
"""
from pathlib import Path
import hashlib
import json

def reconstruct_certificate_bytes():
    base=Path(__file__).resolve().parent/'lambda-certificate-data'
    meta=json.loads((base/'INDEX.json').read_text())
    values=dict(meta['scalars'])
    for field,chunks in meta['arrays'].items():
        data=[]
        for part in chunks:
            raw=(base/part['file']).read_bytes()
            assert len(raw)==part['bytes']
            assert hashlib.sha256(raw).hexdigest()==part['sha256']
            items=json.loads(raw)
            assert len(data)==part['start'] and len(items)==part['count']
            data.extend(items)
        values[field]=data
    obj={key:values[key] for key in meta['field_order']}
    raw=(json.dumps(obj,indent=2)+'\n').encode()
    assert len(raw)==meta['original_bytes']
    assert hashlib.sha256(raw).hexdigest()==meta['original_sha256']
    return raw

def load_certificate_data():
    # --generate may deliberately create a new local candidate certificate.
    full=Path(__file__).resolve().with_name('LAMBDA_PATH_CERTIFICATE_DATA.json')
    return json.loads(full.read_bytes() if full.exists() else reconstruct_certificate_bytes())
