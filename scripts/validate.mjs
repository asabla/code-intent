import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

process.chdir(fileURLToPath(new URL('../', import.meta.url)))
const read = file => readFileSync(file, 'utf8')
const root = 'plugins/code-intent'
const manifest = JSON.parse(read(root + '/plugin.json'))
const claude = JSON.parse(read(root + '/.claude-plugin/plugin.json'))
for (const field of ['name', 'version', 'description', 'repository']) {
  assert.equal(claude[field], manifest[field], field)
}
assert.equal(manifest.name, 'code-intent')
assert.equal(manifest.repository, 'https://github.com/asabla/code-intent')
assert.match(manifest.version, /^\d+\.\d+\.\d+$/)
if (process.env.GITHUB_REF_TYPE === 'tag') {
  assert.equal(process.env.GITHUB_REF_NAME, 'v' + manifest.version)
}

const names = ['configure-readability', 'refactor-readability', 'review-readability']
assert.deepEqual(readdirSync(root + '/skills').sort(), names)
for (const name of names) {
  const dir = root + '/skills/' + name
  const content = read(dir + '/SKILL.md')
  const header = content.match(/^---\n([\s\S]*?)\n---\n/)?.[1]
  assert.ok(header, name)
  assert.ok(header.split('\n').includes('name: ' + name))
  assert.match(header, /^description: .{1,1024}$/m)
  assert.match(header, /^license: MIT$/m)
  assert.equal(read(dir + '/LICENSE'), read('LICENSE'))
  const files = readdirSync(dir + '/references').sort()
  const links = [...content.matchAll(/\]\(([^)]+)\)/g)].map(match => match[1]).sort()
  assert.deepEqual(links, files.map(file => 'references/' + file), name)
  assert.equal(files.length, name === 'configure-readability' ? 21 : 1)
  for (const file of files) {
    assert.ok(read(dir + '/references/' + file).startsWith('# '), file)
  }
  console.log('Verified', name, files.length, 'references')
}
