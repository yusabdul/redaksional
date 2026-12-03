#!/usr/bin/env node
// Usage: node scripts/validate-skills.mjs
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs'
import { join, basename, dirname } from 'node:path'

const errors = []
const readJson = (p) => JSON.parse(readFileSync(p, 'utf8'))

const claude = readJson('.claude-plugin/plugin.json')
const cursor = readJson('.cursor-plugin/plugin.json')
const gemini = readJson('gemini-extension.json')

for (const [label, m] of [['cursor', cursor], ['gemini', gemini]]) {
  if (m.version !== claude.version) errors.push(`${label} version ${m.version} != claude ${claude.version}`)
  if (m.description !== claude.description) errors.push(`${label} description differs from .claude-plugin/plugin.json`)
  if (m.name !== claude.name) errors.push(`${label} name ${m.name} != claude ${claude.name}`)
}
if (JSON.stringify(cursor.skills) !== JSON.stringify(claude.skills)) errors.push('skills paths differ between .claude-plugin and .cursor-plugin')

function parseFrontmatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/)
  if (!m) return null
  const out = {}
  const lines = m[1].split(/\r?\n/)
  for (let i = 0; i < lines.length; i++) {
    const kv = lines[i].match(/^([A-Za-z_][\w-]*):\s*(.*)$/)
    if (!kv) continue
    let [, key, val] = kv
    if (/^[>|]-?$/.test(val)) {
      const block = []
      while (i + 1 < lines.length && /^\s+\S/.test(lines[i + 1])) block.push(lines[++i].trim())
      val = block.join(' ')
    }
    out[key] = val.replace(/^["']|["']$/g, '')
  }
  return out
}

const findSkills = (dir, out = []) => {
  if (!existsSync(dir)) return out
  for (const n of readdirSync(dir)) {
    if (n.startsWith('.') || n === 'node_modules') continue
    const p = join(dir, n)
    if (statSync(p).isDirectory()) findSkills(p, out)
    else if (n === 'SKILL.md') out.push(p)
  }
  return out
}

const seen = new Map()
let count = 0
for (const root of claude.skills) {
  if (!existsSync(root)) { errors.push(`skills path ${root} does not exist`); continue }
  for (const file of findSkills(root)) {
    count++
    const raw = readFileSync(file, 'utf8')
    if (raw.includes('GITHUB_USER')) errors.push(`${file}: contains placeholder GITHUB_USER`)
    const fm = parseFrontmatter(raw)
    if (!fm) { errors.push(`${file}: missing frontmatter`); continue }
    const folder = basename(dirname(file))
    if (!fm.name) errors.push(`${file}: missing name`)
    else {
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(fm.name)) errors.push(`${file}: name "${fm.name}" is not kebab-case`)
      if (fm.name.length > 64) errors.push(`${file}: name longer than 64 chars`)
      if (fm.name !== folder) errors.push(`${file}: name "${fm.name}" != folder "${folder}"`)
      if (seen.has(fm.name)) errors.push(`${file}: duplicate name, also in ${seen.get(fm.name)}`)
      seen.set(fm.name, file)
    }
    if (!fm.description) errors.push(`${file}: missing description`)
    else {
      if (fm.description.length > 200) errors.push(`${file}: description is ${fm.description.length} chars (max 200 for Claude.ai)`)
      if (!/\bUse when\b/i.test(fm.description)) errors.push(`${file}: description missing "Use when" trigger clause`)
    }
  }
}

const stated = claude.description.match(/(\d+)\s+(?:\S+\s+){0,5}?skills?\b/i)
if (stated && Number(stated[1]) !== count) errors.push(`manifest description says ${stated[1]} skills, found ${count}`)

if (errors.length) {
  console.error(errors.map((e) => `FAIL ${e}`).join('\n'))
  process.exit(1)
}
console.log(`OK ${count} skill(s), version ${claude.version}`)
