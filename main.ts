f=require('fs'),e=process.env,i=e.MAKEFUN_INPUT_DIR||'/input',o=e.MAKEFUN_OUTPUT_DIR||'/output'
;[p]=f.globSync(i+'/*.in'),f.writeFileSync(o+'/'+p.slice(i.length+1,-2)+'out',(f.readFileSync(p)+'').replace(/\d+\s+|([A-Z])\1*/g,(m,c)=>c?m.length+c:''))
