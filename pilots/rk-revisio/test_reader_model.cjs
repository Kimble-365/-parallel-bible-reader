const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=fs.readFileSync(__dirname+'/reader-demo.js','utf8');
const fixture=fs.readFileSync(__dirname+'/generated/JHN.rk-revision-demo.json','utf8');
function model(hostname){
    const context={window:{},location:{hostname},Response,DecompressionStream,TextDecoder};
    vm.runInNewContext(source,context);
    return context.window.RkRevisionDemo;
}
function file(data,name='fixture.json'){
    const blob=new Blob([data]);
    return {name,size:blob.size,stream:()=>blob.stream()};
}
test('loopback and exact synthetic payload',async()=>{
    await assert.rejects(model('example.org').importFixture(file(fixture)));
    const local=model('127.0.0.1');
    assert.equal(local.rows('JHN'),null);
    await assert.rejects(local.importFixture(file(fixture.replace('RK-DEMO-001','real-case'))));
    await local.importFixture(file(fs.readFileSync(__dirname+'/generated/JHN.rk-revision-demo.json.gz'),'fixture.gz'));
    assert.equal(local.rows('GEN'),null);
    assert.equal(local.rows('JHN')[0][1],16);
});
