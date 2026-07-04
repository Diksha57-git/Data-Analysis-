import numpy as np

def calculate(list):

    if(len(list)!=9):
        raise ValueError("List must contain nine numbers.")
    
    Arr=np.array(list).reshape(3,3)

    calculations={
        'mean': [
            Arr.mean(axis=0).tolist(),
            Arr.mean(axis=1).tolist(),
            Arr.mean().tolist()
                ],

        'variance':[ 
            Arr.var(axis=0).tolist(),
            Arr.var(axis=1).tolist(),
            Arr.var().tolist()
                ],
        'standard deviation':[
            Arr.std(axis=0).tolist(),
             Arr.std(axis=1).tolist(),
            Arr.std().tolist()
            ],
        'max':[
            Arr.max(axis=0).tolist(),
            Arr.max(axis=1).tolist(),
            Arr.max().tolist()
               ],
        'min':[
            Arr.min(axis=0).tolist(),
            Arr.min(axis=1).tolist(),
            Arr.min().tolist()
               ],
        'sum':[
            Arr.sum(axis=0).tolist(),
            Arr.sum(axis=1).tolist(),
            Arr.sum().tolist()
        ]
        
    }
    
    return calculations