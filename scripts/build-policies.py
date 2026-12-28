"""Build the static guide and the reusable instruction documents."""

from html import escape
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / 'content'
DIST = ROOT / 'docs'


def read_json(name):
    return json.loads((CONTENT / name).read_text())


def render_list(items, ordered=False, css_class=''):
    tag = 'ol' if ordered else 'ul'
    class_attribute = f' class="{css_class}"' if css_class else ''
    rows = '\n'.join(f'  <li>{escape(item)}</li>' for item in items)
    return f'<{tag}{class_attribute}>\n{rows}\n</{tag}>'


def render_procedure(steps):
    items = []
    for instruction, description in steps:
        items.append(
            f'<li><h3>{escape(instruction)}</h3>'
            f'<p>{escape(description)}</p></li>'
        )
    return '<ol class="repository-procedure">' + '\n'.join(items) + '</ol>'


def render_policy(policy):
    key = policy['id']
    name = escape(policy['name'])
    check_rows = '\n'.join(
        f'<tr><th scope="row"><code>{escape(rule)}</code></th>'
        f'<td>{escape(purpose)}</td><td>{escape(setting)}</td></tr>'
        for rule, purpose, setting in policy['checks']
    )
    config_blocks = '\n'.join(
        f'<h4>{escape(label)}</h4><pre tabindex="0"><code>{escape(code)}</code></pre>'
        for label, language, code in policy['configurations']
    )
    sources = '\n'.join(
        f'<li><a href="{escape(url, quote=True)}">{escape(title)}</a></li>'
        for title, url in policy['sources']
    )
    opened = ''
    legacy_anchor = '<span id="go" class="anchor-target"></span>' if key == 'go' else ''
    rank = f'TIOBE {policy["rank"]:02d}' if policy['rank'] else 'Supplementary'
    aliases = {'typescript': 'javascript typescript jsx tsx', 'visual-basic': 'vb vb.net visual basic', 'sql': 'postgres postgresql mysql sqlite t-sql tsql transact-sql oracle', 'delphi': 'object pascal free pascal fpc', 'csharp': 'csharp dotnet .net'}
    search = escape(policy['name'].lower() + ' ' + aliases.get(key, ''), quote=True)
    return f'''
+<details class="language-policy" id="policy-{key}" data-language-name="{search}"{opened}>
+  <summary><span><strong><span class="policy-rank">{rank}</span>{name}</strong><span class="policy-summary">{escape(policy['tools'])}</span></span><span class="disclosure-symbol" aria-hidden="true">+</span></summary>
+  <div class="policy-body">
+    {legacy_anchor}
+    <p class="policy-origin">{escape(policy['origin'])}</p>
+    <h3>Select the tools</h3>
+    {render_list(policy['select'], ordered=True)}
+    <h3>Configure the checks</h3>
+    <div class="table-container"><table class="rules-table"><caption>{name}: selected checks</caption><thead><tr><th scope="col">Check</th><th scope="col">Purpose</th><th scope="col">Setting</th></tr></thead><tbody>{check_rows}</tbody></table></div>
+    {render_list(policy['limits'])}
+    <h3>Review the code</h3>
+    {render_list(policy['review'])}
+    <div class="information-block"><h4>Limits of automated checks</h4><p>{escape(policy['gap'])}</p></div>
+    <h3>Alternative</h3><p>{escape(policy['alternative'])}</p>
+    <details class="configuration"><summary>Configuration and commands<span class="disclosure-symbol" aria-hidden="true">+</span></summary><div class="configuration-body"><p>{escape(policy['config_note'])}</p>{config_blocks}<h4>Check commands</h4><pre tabindex="0"><code>{escape(policy['commands'])}</code></pre><p>{escape(policy['command_note'])}</p><p class="caption">The examples are configuration fragments. The repository's pinned tools determine which settings are supported.</p></div></details>
+    <h3>Sources</h3><ul class="source-links">{sources}</ul>
+    <div class="policy-actions"><a class="button secondary" href="#instructions" data-language-instructions="{key}">Use {name} instructions</a><a href="prompts/{key}.md" download>Download Markdown</a></div>
+  </div>
+</details>'''.replace('\n+', '\n')


def render_policies(policies):
    rows = []
    for policy in policies:
        rank = str(policy['rank']) if policy['rank'] else 'Supplement'
        rows.append(
            f'<tr><td>{rank}</td><th scope="row"><a href="#policy-{policy["id"]}" data-policy-link="{policy["id"]}">{escape(policy["name"])}</a></th>'
            f'<td>{escape(policy["tools"])}</td></tr>'
        )
    table_rows = '\n'.join(rows)
    guides = '\n'.join(render_policy(policy) for policy in policies)
    return f'''
<section id="languages" class="doc-section" aria-labelledby="languages-title">
  <h2 id="languages-title"><span class="section-number">6</span>Language checks</h2>
  <p>Use the existing tools when they support the required checks. Add a tool only if an identified gap requires it.</p>
  <div id="language-selection" class="information-block"><h3>Coverage and ranking</h3><p>The 20 ranked entries follow the <a href="https://www.tiobe.com/tiobe-index/">TIOBE Index for October 2026</a>.</p><p>TIOBE measures language popularity. It does not rank language quality or source-code volume.</p><p>TypeScript is included with JavaScript. Visual Basic refers to .NET. HTML/CSS is supplementary coverage.</p></div>
  <details class="ranking"><summary>Inspect the language list and tool coverage<span class="disclosure-symbol" aria-hidden="true">+</span></summary><div class="table-container"><table class="coverage-table"><caption>TIOBE October 2026: 20 ranked entries, plus HTML/CSS</caption><thead><tr><th scope="col">Rank</th><th scope="col">Language or variant</th><th scope="col">Candidate tools</th></tr></thead><tbody>{table_rows}</tbody></table></div></details>
  <div class="information-block"><h3>Set limits for the repository</h3><p>The configuration examples illustrate supported settings. Their numeric values are policy examples, not experimentally established limits.</p><p>Assess each proposed limit on representative code. Keep stricter existing limits.</p></div>
  <div class="language-search"><label for="language-filter">Find a language</label><div><input id="language-filter" type="search" placeholder="For example, Rust, SQL, or C++" autocomplete="off" disabled><button id="clear-language-filter" class="button secondary" type="button">Clear</button></div><p id="language-count" class="caption" role="status">21 guides available.</p></div>
  <div class="language-policies">{guides}</div>
  <p id="language-empty" class="information-block" hidden>No matching language. Clear the search to show all guides.</p>
</section>'''


def render_evidence(evidence):
    entries = []
    for item in evidence:
        entries.append(f'''<article class="evidence-entry" id="study-{item['id']}">
  <div class="evidence-label"><span>{item['id']}</span><span>{escape(item['kind'])}</span></div>
  <h3>{escape(item['topic'])}</h3>
  <dl><div><dt>Finding or guidance</dt><dd>{escape(item['finding'])} <a href="{escape(item['url'], quote=True)}">[{item['id']}]</a></dd></div><div><dt>Limit</dt><dd>{escape(item['limit'])}</dd></div><div><dt>Application in this guide</dt><dd>{escape(item['application'])}</dd></div></dl>
</article>''')
    return '''<section id="research" class="doc-section" aria-labelledby="research-title"><span id="evidence" class="anchor-target"></span>
<h2 id="research-title"><span class="section-number">2</span>Research and limits</h2>
<p>These sources explain the basis and limits of the recommendations. The application statements below are interpretations for this guide.</p>
<div class="table-container"><table><caption>Source types</caption><thead><tr><th scope="col">Type</th><th scope="col">What it establishes</th></tr></thead><tbody><tr><th scope="row">Empirical research</th><td>Results for the participants, code, and tasks studied.</td></tr><tr><th scope="row">Official guidance</th><td>A community or maintainer recommendation.</td></tr><tr><th scope="row">Repository policy</th><td>A local rule, such as one blank line or a numeric limit.</td></tr></tbody></table></div>
''' + '\n'.join(entries) + '''
<div class="information-block"><h3>Assess the policy in your repository</h3><ol><li>Select representative code before you enable a new rule.</li><li>Ask reviewers to identify the operations and error paths.</li><li>Compare comprehension errors and review effort after the change.</li><li>Record exceptions when a rule separates related work.</li></ol><p>These observations support a local decision. They are not a controlled experiment.</p></div>
</section>'''


def render_bibliography(evidence):
    entries = []
    for item in evidence:
        entries.append(f'<li><span class="reference-id">{item["id"]}</span><div><a href="{escape(item["url"], quote=True)}">{escape(item["title"])}</a><p>{escape(item["authors"])}</p><p>{escape(item["publication"])}</p></div></li>')
    return '<h3>Research and guidance references</h3><ol class="bibliography">' + '\n'.join(entries) + '</ol>'



def write_instructions(policies, general):
    prompt_dir = DIST / 'prompts'
    prompt_dir.mkdir(exist_ok=True)
    (prompt_dir / 'general-instructions.md').write_text(general)
    for policy in policies:
        parts = [general.rstrip(), f"\n# Language policy: {policy['name']}"]
        parts.append(f"\nPolicy status: {policy['origin'].rstrip('.')}.")
        parts.append('\n## Select the tools\n')
        parts.extend(f'{n}. {text}' for n, text in enumerate(policy['select'], 1))
        parts.append('\n## Configure the checks\n')
        for rule, purpose, setting in policy['checks']:
            parts.append(f'- {rule}: {purpose} Setting: {setting}.')
        parts.extend(f'- {text}' for text in policy['limits'])
        parts.append('\n## Review the code\n')
        parts.extend(f'{n}. {text}' for n, text in enumerate(policy['review'], 1))
        parts.extend(['\nCheck limits\n', policy['gap'], '\n## Alternative\n', policy['alternative']])
        parts.extend(['\n## Configuration\n', policy['config_note']])
        for label, language, code in policy['configurations']:
            parts.append(f'\n### {label}\n\n```{language}\n{code}\n```')
        parts.extend(['\n## Check commands\n', f"```text\n{policy['commands']}\n```", policy['command_note']])
        parts.append('\nThe examples are configuration fragments. The pinned tools determine which settings are supported.')
        parts.append('\n## Sources\n')
        parts.extend(f'- {title}: {url}' for title, url in policy['sources'])
        parts.append('\nTool documentation was reviewed on 25 October 2026.')
        (prompt_dir / f"{policy['id']}.md").write_text('\n'.join(parts) + '\n')


def main():
    policies = read_json('policies.json')
    evidence = read_json('evidence.json')
    examples = read_json('examples.json')
    procedures = read_json('procedures.json')
    general = (CONTENT / 'general-instructions.md').read_text()

    replacements = {
        '{{BEFORE_CODE}}': escape(examples['go']['before']),
        '{{AFTER_CODE}}': escape(examples['go']['grouped']),
        '{{EXISTING_PROCEDURE}}': render_procedure(procedures['existing']),
        '{{LANGUAGE_POLICIES}}': render_policies(policies),
        '{{EVIDENCE_SECTION}}': render_evidence(evidence),
        '{{BIBLIOGRAPHY}}': render_bibliography(evidence),
        '{{INSTRUCTION_OPTIONS}}': '<option value="general">General requirements</option>' + ''.join(f'<option value="{p["id"]}">{escape(p["name"])}</option>' for p in policies),
        '{{GENERAL_INSTRUCTIONS}}': escape(general),
    }
    page = (CONTENT / 'page.html').read_text()
    for marker, value in replacements.items():
        page = page.replace(marker, value)
    page = '\n'.join(line.rstrip() for line in page.splitlines()) + '\n'
    (DIST / 'index.html').write_text(page)

    data = {'examples': examples, 'procedures': procedures}
    (DIST / 'guide-data.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    write_instructions(policies, general)
    print(f'Built the evidence guide and {len(policies) + 1} instruction documents.')


if __name__ == '__main__':
    main()
