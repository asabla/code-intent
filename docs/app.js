'use strict';

let exampleLanguage = 'go';
let exampleStage = 'grouped';
const instructionSelect = document.getElementById('instruction-language');
const instructionText = document.getElementById('instruction-text');
const instructionStatus = document.getElementById('instruction-status');
const copyInstructions = document.getElementById('copy-instructions');
const downloadInstructions = document.getElementById('download-instructions');
const instructionFiles = Object.fromEntries(
  [...instructionSelect.options].map(option => [
    option.value,
    option.value === 'general' ? 'general-instructions.md' : option.value + '.md'
  ])
);

// The initial document is part of the HTML and works without a network request.
const instructionCache = new Map([
  ['general', Promise.resolve(instructionText.textContent)]
]);
let currentInstruction = instructionText.textContent;
let instructionRequest = 0;

function highlight(source) {
  const escaped = source.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  return escaped.replace(
    /\b(func|function|async|await|const|var|if|return|def|nil|string|error|byte|void)\b/g,
    '<span class="kw">$1</span>'
  );
}

function activateTab(button) {
  button.parentElement.querySelectorAll('[role="tab"]').forEach(tab => {
    const active = tab === button;
    tab.setAttribute('aria-selected', String(active));
    tab.tabIndex = active ? 0 : -1;
  });
}

function renderExample(examples) {
  const example = examples[exampleLanguage];
  const stage = exampleStage;
  document.getElementById('before-code').innerHTML = highlight(example.before);
  document.getElementById('after-code').innerHTML = highlight(example[stage]);
  document.getElementById('after-label').textContent = stage === 'grouped'
    ? 'After: grouped statements'
    : 'After: extracted function';
  document.getElementById('example-explanation').textContent = example[stage + 'Note'];
  document.querySelectorAll('.example-file').forEach(element => {
    element.textContent = example.file;
  });
}

function renderProcedure(steps) {
  const list = document.createElement('ol');
  list.className = 'repository-procedure';

  steps.forEach(([instruction, description]) => {
    const item = document.createElement('li');
    const heading = document.createElement('h3');
    const paragraph = document.createElement('p');
    heading.textContent = instruction;
    paragraph.textContent = description;
    item.append(heading, paragraph);
    list.append(item);
  });

  document.getElementById('adoption-steps').replaceChildren(list);
}

function attachExampleControls(examples) {
  document.querySelectorAll('[data-language]').forEach(button => {
    button.addEventListener('click', () => {
      exampleLanguage = button.dataset.language;
      activateTab(button);
      document.getElementById('example-panels').setAttribute('aria-labelledby', button.id);
      renderExample(examples);
    });
  });

  document.querySelectorAll('[data-stage]').forEach(button => {
    button.addEventListener('click', () => {
      exampleStage = button.dataset.stage;
      document.querySelectorAll('[data-stage]').forEach(item => {
        item.setAttribute('aria-pressed', String(item === button));
      });
      renderExample(examples);
    });
  });
}

function attachProcedureControls(procedures) {
  document.querySelectorAll('[data-project]').forEach(button => {
    button.addEventListener('click', () => {
      activateTab(button);
      document.getElementById('adoption-steps').setAttribute('aria-labelledby', button.id);
      renderProcedure(procedures[button.dataset.project]);
    });
  });
}

async function loadGuideData() {
  const controls = document.querySelectorAll('[data-language], [data-stage], [data-project]');
  controls.forEach(button => { button.disabled = true; });

  try {
    const response = await fetch('guide-data.json');
    if (!response.ok) throw new Error('Guide data request failed');
    const data = await response.json();

    attachExampleControls(data.examples);
    attachProcedureControls(data.procedures);
    renderExample(data.examples);
    controls.forEach(button => { button.disabled = false; });
  } catch {
    const status = document.getElementById('example-status');
    status.textContent = 'The controls are not available. The Go example and existing repository procedure remain visible.';
  }
}

// Arrow keys select adjacent tabs. Home and End select the first and last tab.
function attachTabKeyboardControls() {
  document.querySelectorAll('[role="tablist"]').forEach(list => {
    list.addEventListener('keydown', event => {
      if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
      const tabs = [...list.querySelectorAll('[role="tab"]')];
      const current = tabs.indexOf(document.activeElement);
      if (current < 0 || tabs[current].disabled) return;
      event.preventDefault();

      let next = event.key === 'ArrowRight'
        ? (current + 1) % tabs.length
        : (current - 1 + tabs.length) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      tabs[next].focus();
      tabs[next].click();
    });
  });
}

async function getInstruction(key) {
  if (!instructionCache.has(key)) {
    const pending = fetch('prompts/' + instructionFiles[key]).then(response => {
      if (!response.ok) throw new Error('Instruction request failed');
      return response.text();
    }).catch(error => {
      instructionCache.delete(key);
      throw error;
    });
    instructionCache.set(key, pending);
  }
  return instructionCache.get(key);
}

async function selectInstruction(key) {
  if (!Object.hasOwn(instructionFiles, key)) return;
  const request = ++instructionRequest;
  const filename = instructionFiles[key];
  instructionSelect.value = key;
  document.getElementById('instruction-filename').textContent = filename;
  downloadInstructions.href = 'prompts/' + filename;
  copyInstructions.disabled = true;
  instructionStatus.textContent = 'Loading the instruction document.';

  try {
    const text = await getInstruction(key);
    if (request !== instructionRequest) return;
    currentInstruction = text;
    instructionText.textContent = text;
    instructionText.scrollTop = 0;
    instructionStatus.textContent = '';
    copyInstructions.disabled = false;
  } catch {
    if (request !== instructionRequest) return;
    instructionText.textContent = 'The instruction document is not available. Use the download link.';
    instructionStatus.textContent = 'The document could not load.';
  }
}

async function copyText(text, fallbackElement) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    if (fallbackElement) {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(fallbackElement);
      selection.removeAllRanges();
      selection.addRange(range);
      fallbackElement.focus();
    }
    return false;
  }
}

function attachInstructionControls() {
  instructionSelect.addEventListener('change', () => {
    selectInstruction(instructionSelect.value);
  });

  copyInstructions.addEventListener('click', async () => {
    const copied = await copyText(currentInstruction, instructionText);
    instructionStatus.textContent = copied
      ? 'Instructions copied.'
      : 'The text is selected. Use the Copy command on your device.';
  });

  document.querySelectorAll('[data-language-instructions]').forEach(link => {
    link.addEventListener('click', () => {
      selectInstruction(link.dataset.languageInstructions);
    });
  });

  copyInstructions.disabled = false;
}

function openLinkedPolicy() {
  let key = location.hash.slice(1);
  if (key === 'go') key = 'policy-go';
  if (!key.startsWith('policy-')) return;

  const policy = document.getElementById(key);
  if (!policy || !policy.matches('details.language-policy')) return;
  document.getElementById('language-filter').value = '';
  filterLanguages();
  policy.open = true;
}

function updateNavigation() {
  const current = location.hash || '#purpose';
  document.querySelectorAll('.contents nav a').forEach(link => {
    if (link.getAttribute('href') === current) {
      link.setAttribute('aria-current', 'location');
    } else {
      link.removeAttribute('aria-current');
    }
  });
}

function attachNavigation() {
  document.getElementById('contents').open = window.matchMedia('(min-width: 901px)').matches;

  document.querySelectorAll('[data-policy-link]').forEach(link => {
    link.addEventListener('click', () => {
      document.getElementById('language-filter').value = '';
      filterLanguages();
      document.getElementById('policy-' + link.dataset.policyLink).open = true;
    });
  });

  window.addEventListener('hashchange', () => {
    openLinkedPolicy();
    updateNavigation();
  });
  openLinkedPolicy();
  updateNavigation();
}

document.getElementById('share-button').addEventListener('click', async () => {
  const copied = await copyText(location.origin + location.pathname);
  const message = copied ? 'Page link copied.' : 'Copy the URL from the address bar.';
  document.getElementById('share-status').textContent = message;
  document.getElementById('share-button').textContent = message;
});

function filterLanguages() {
  const query = document.getElementById('language-filter').value.trim().toLowerCase();
  let shown = 0;
  document.querySelectorAll('details.language-policy').forEach(policy => {
    const matches = query === 'r'
      ? policy.id === 'policy-r'
      : policy.dataset.languageName.includes(query);
    policy.hidden = !matches;
    if (matches) shown += 1;
  });
  document.getElementById('language-count').textContent = shown + ' of 21 guides shown.';
  document.getElementById('language-empty').hidden = shown > 0;
}

const languageFilter = document.getElementById('language-filter');
languageFilter.disabled = false;
languageFilter.addEventListener('input', filterLanguages);
document.getElementById('clear-language-filter').addEventListener('click', () => {
  languageFilter.value = '';
  filterLanguages();
  languageFilter.focus();
});

attachNavigation();
attachTabKeyboardControls();
attachInstructionControls();
loadGuideData();
