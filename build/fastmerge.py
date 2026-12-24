"""Same result as kit.merge, but joins mesh data directly instead of calling an operator per group."""
def fmerge(skip=()):
    import collections
    TM=[0,0,0]; T0=time.time()
    G=collections.defaultdict(list)
    for o in list(S.objects):
        if o.type in('MESH','FONT') and o.name not in skip and not o.children: G[o.parent].append(o)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); done=[]; dead=[]; junk=[]
    for p,L in G.items():
        if len(L)<2: continue
        a=next((o for o in L if o.type=='MESH'),L[0]); inv=a.matrix_basis.inverted() if a.matrix_parent_inverse==Matrix() else (a.matrix_parent_inverse@a.matrix_basis).inverted(); bm=bmesh.new(); ms=[]; tmp=[]
        for o in [a]+[o for o in L if o is not a]:
            q0=time.time(); me=o.data.copy() if o.type=='MESH' and not o.modifiers else D.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); TM[0]+=time.time()-q0; tmp.append(me); me.transform(inv@o.matrix_parent_inverse@o.matrix_basis); mp=[]
            for m in me.materials:
                m=m.original if m else None
                if m not in ms: ms.append(m)
                mp.append(ms.index(m))
            n=len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
            for f in bm.faces[n:]: f.material_index=mp[min(f.material_index,len(mp)-1)] if mp else 0
        out_=D.meshes.new(a.name); bm.to_mesh(out_); bm.free(); [out_.materials.append(m) for m in ms]; done.append((a,out_)); dead+=[o for o in L if o is not a]; junk+=tmp
    q0=time.time(); TM[1]=q0-T0
    for a,me in done:
        if a.type=='MESH': a.modifiers.clear(); a.data=me
        else: b=D.objects.new(a.name,me); link(b,a.parent); b.matrix_parent_inverse=a.matrix_parent_inverse; b.matrix_basis=a.matrix_basis; dead.append(a)
    TM[2]=time.time()-q0; q0=time.time(); D.batch_remove(dead+junk); print('T parts: get %.1f, join total %.1f, assign %.1f, delete %.1f'%(*TM,time.time()-q0),flush=True)
