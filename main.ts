f=require('fs'),[p]=f.globSync(process.env.MAKEFUN_INPUT_DIR+'/*')
f.writeFileSync(p.replace('in','out').replace(/in$/,'out'),f.readFileSync(p,'utf8').replace(/\d+\s+|(.)\1*/g,(m,c)=>c?m.length+c:''))