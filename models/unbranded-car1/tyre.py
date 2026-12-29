"""Plain tyre with modelled tread, radius 0.32 m, no lettering."""
import bpy,numpy as np
def build(mat):
    rub=mat('rubber',(.018,.018,.019),.72); nt=rub.node_tree; b=nt.nodes['Principled BSDF']
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='dust'; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=38; no.inputs['Detail'].default_value=8
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    nt.links.new(at.outputs['Fac'],mu.inputs[0]); nt.links.new(no.outputs[0],mu.inputs[1]); nt.links.new(mu.outputs[0],mx.inputs[0])
    mx.inputs[6].default_value=(.017,.017,.018,1); mx.inputs[7].default_value=(.16,.14,.12,1); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=900
    nt.links.new(n2.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    def tyre():
        NC=1008; R=.32
        x=np.linspace(-.086,.086,130); crown=R-.004*(x/.086)**2
        th=np.linspace(0,1,16)[1:]
        # shoulder, sidewall down to the rim
        sx=np.array([.0905,.0945,.098,.101,.1035,.1048,.105,.1045,.103,.1035,.1005,.097,.092,.085,.076,.066]); sr=np.array([.3148,.3128,.310,.306,.300,.292,.283,.273,.264,.258,.250,.243,.2415,.2395,.2375,.237])
        X=np.concatenate([-sx[::-1],x,sx]); RR=np.concatenate([sr[::-1],crown,sr]); n=len(X)
        a=np.arange(NC)*2*np.pi/NC; A,XX=np.meshgrid(a,X,indexing='ij'); D=np.zeros_like(A)
        groove=np.zeros_like(X)
        for g in(-.052,-.018,.018,.052): groove=np.maximum(groove,np.clip((.0052-abs(X-g))/.0012,0,1))
        P=84; pitch=2*np.pi/P; ax=abs(XX)
        def slit(ph,w): 
            q=((A/pitch+ph)%1); q=np.minimum(q,1-q)*pitch*R; return np.clip((w-q)/.0009,0,1)
        sh=slit(.18*np.sin((ax-.057)*30)+XX*2.0,.0021)*(ax>.060)*np.clip((.0885-ax)/.004,0,1)*.9
        mid=slit(XX*9,.0014)*(ax>.0245)*(ax<.041)*.7
        ctr=slit(XX*-12+.5,.0013)*(ax<.0085)*0
        D=np.maximum(np.maximum(groove[None,:],sh),np.maximum(mid,ctr))
        D=D*(RR>.31)[None,:]      # tread only, never the inner edge at the rim
        r=RR[None,:]-.0068*D
        V=np.stack([XX,r*np.cos(A),r*np.sin(A)],-1).reshape(-1,3)
        i=np.arange(NC)[:,None]; j=np.arange(n-1)[None,:]; i2=(i+1)%NC
        F=np.stack([i*n+j,i2*n+j,i2*n+j+1,i*n+j+1],-1).reshape(-1,4)
        me=bpy.data.meshes.new('tyre'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel())
        me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F))
        me.polygons.foreach_set('loop_start',np.arange(0,F.size,4)); me.update(calc_edges=True); me.validate()
        me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(rub)
        d=np.clip(D*.9+np.exp(-((ax-.09)/.012)**2)*.25+.10,0,1); q=me.attributes.new('dust','FLOAT','POINT'); q.data.foreach_set('value',d.ravel().astype('f4'))
        return me
    return tyre()
