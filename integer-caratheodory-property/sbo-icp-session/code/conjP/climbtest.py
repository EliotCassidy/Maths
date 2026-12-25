import pickle,sys
sys.argv=['x','5','0','3']
exec(open('climb.py').read().split('X=init()')[0])
import kcube
data=pickle.load(open('codes5.pkl','rb'))
for mask,idp,N in data:
    X=kcube.mask2set(mask,5)
    r,w=py_query(X,5)
    if r=='sat':
        print('sat orbit',X,w, 'bestF',bestF(X,starts=20)[0])
