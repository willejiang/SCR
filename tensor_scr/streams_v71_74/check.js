const fs=require('fs'),vm=require('vm'),assert=require('assert');
const script=fs.readFileSync('VIEW.html','utf8').split('<script>')[1].split('</script>')[0]
const el={'#flow':{value:'repeat'},'#step':{},'#tick':{},'#cards':{},'#fact':{}}
vm.runInNewContext(script,{document:{querySelector:k=>el[k]}})
assert(el['#cards'].innerHTML.includes('蓝23号2kg'))
assert(el['#cards'].innerHTML.includes('独立 Token 窗口'))
for(const name of ['dense','repeat','swap']){
  el['#flow'].value=name;el['#flow'].onchange()
  for (let t=0;t<=512;t++){
    el['#step'].value=t;el['#step'].oninput()
    const html=el['#cards'].innerHTML
    assert(!html.includes('undefined'))
    assert.equal((html.match(/<article/g)||[]).length,name==='swap'?2:11)
  }
}
console.log('1539 frames OK')
