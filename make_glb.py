# Export the aligned raw model (work/unf/raw_mesh.npz) as a web GLB: wall frame (x right, y up, z out of wall),
# textures downscaled to 4096 px JPEG.
import numpy as np,trimesh,io,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
z=np.load('work/unf/raw_mesh.npz'); p=np.load('work/unf/proxy.npz'); N0,up,rt=p['N0'],p['up'],p['rt']
R=np.stack([rt,up,N0]); V=z['V']@R.T; V-=[(V[:,0].min()+V[:,0].max())/2,V[:,1].min(),(V[:,2].min()+V[:,2].max())/2]
sc=trimesh.Scene()
for k,t in enumerate(z['TEX']):
    F=z['F'][z['TI']==k]; used=np.unique(F); remap=np.full(len(V),-1); remap[used]=np.arange(len(used))
    img=Image.open(str(t)).convert('RGB').resize((4096,4096),Image.LANCZOS)
    b=io.BytesIO(); img.save(b,'JPEG',quality=85); img=Image.open(io.BytesIO(b.getvalue()))
    mat=trimesh.visual.material.PBRMaterial(baseColorTexture=img,metallicFactor=0.0,roughnessFactor=1.0)
    m=trimesh.Trimesh(V[used],remap[F],visual=trimesh.visual.TextureVisuals(uv=z['UV'][used],material=mat),process=False)
    sc.add_geometry(m,node_name='wall%d'%k)
print('extent m',(V.max(0)-V.min(0)).round(2))
sc.export(sys.argv[1])
