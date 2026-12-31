// 마취 원리 인터랙티브의 계산 모델 검사
// 사용: node scripts/test-anesthesia-model.mjs <html>
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const html = readFileSync(process.argv[2], 'utf8');
const src = html.match(/<script id="model">([\s\S]*?)<\/script>/)?.[1];
if (!src) throw new Error('#model 스크립트가 없습니다');
const Model = vm.runInNewContext(src + '\n;Model');


const M = Model, near = (a, b, e = 0.001) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const run = (s, ms, sp = 1) => { for (let t = 0; t < ms; t += 50) s = M.tick(s, 50, sp); return s; };
const numb = run(M.anesthetize(M.initial()), 7000);

test('통과형 비율', () => { near(M.freeFraction(7.4), .240); near(M.freeFraction(7.0), .112); near(M.freeFraction(6.4), .031); });
test('마취 전에는 두 신호 모두 1', () => { near(M.signal(M.initial(), 'cold'), 1); near(M.signal(M.initial(), 'press'), 1); });
test('정상 조직: 통증 0, 압력 일부', () => { near(M.signal(numb, 'cold'), 0); near(M.signal(numb, 'press'), .35); });
test('퍼지는 동안 통증이 압력보다 먼저 준다', () => {
  const s = run(M.anesthetize(M.initial()), 3000);
  assert.ok(M.signal(s, 'cold') < M.signal(s, 'press'));
});
test('두 원인이 각각, 또 함께 통증을 남긴다', () => {
  const acid = M.signal(M.setPH(numb, 6.4), 'cold'), res = M.signal(M.setInflamed(numb, true), 'cold');
  const both = M.signal(M.setPH(M.setInflamed(numb, true), 6.4), 'cold');
  assert.ok(acid > 0.05 && res > 0.05 && both > acid && both > res && both < 1);
});
test('염증은 잘 안 듣는 통로만 바꾸고 산성도는 그대로 둔다', () => {
  const on = M.setInflamed(M.initial(), true), off = M.setInflamed(on, false);
  assert.deepEqual([on.pH, on.resistant, off.pH, off.resistant], [7.4, true, 7.4, false]);
  assert.equal(M.setInflamed(M.setPH(numb, 6.8), true).pH, 6.8);
});
test('환자 반응 문구', () => {
  assert.equal(M.reply(M.initial(), 'cold'), '앗, 아파요!');
  assert.equal(M.reply(M.initial(), 'press'), '누르는 게 느껴져요');
  assert.equal(M.reply(numb, 'cold'), '아무 느낌 없어요');
  assert.equal(M.reply(numb, 'press'), '누르는 느낌은 나요');
  assert.equal(M.reply(M.setInflamed(numb, true), 'cold'), '아직 아파요');
});
test('연달아 마취해도 경과가 유지된다', () => {
  const s = run(M.anesthetize(M.initial()), 2000); assert.equal(M.anesthetize(s).onset, s.onset);
});
test('퍼지는 중 염증을 켜도 경과가 유지된다', () => {
  const s = run(M.anesthetize(M.initial()), 2000); assert.equal(M.setInflamed(s, true).onset, s.onset);
});
test('탭 복귀 때 건너뛰지 않는다', () => {
  const s = M.anesthetize(M.initial()); near(M.tick(s, 60000, 1).onset, M.tick(s, 100, 1).onset);
});
test('산성도는 범위를 벗어나지 않는다', () => { assert.equal(M.setPH(numb, 3).pH, 6.4); assert.equal(M.setPH(numb, 9).pH, 7.4); });
