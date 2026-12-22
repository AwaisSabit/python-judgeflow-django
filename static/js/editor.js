// JudgeFlow code editor: line numbers, Tab handling, run/submit,
// hints and the commented-solution unlock.
(function () {
  var editor = document.getElementById('code-editor');
  if (!editor) return;
  var lineNumbers = document.getElementById('line-numbers');
  var resultBox = document.getElementById('result-box');
  var config = window.JUDGEFLOW || {};

  function refreshLineNumbers() {
    var count = editor.value.split('\n').length;
    var lines = [];
    for (var i = 1; i <= count; i++) lines.push(i);
    lineNumbers.textContent = lines.join('\n');
    lineNumbers.scrollTop = editor.scrollTop;
  }
  editor.addEventListener('input', refreshLineNumbers);
  editor.addEventListener('scroll', function () {
    lineNumbers.scrollTop = editor.scrollTop;
  });
  refreshLineNumbers();

  editor.addEventListener('keydown', function (event) {
    if (event.key === 'Tab') {
      event.preventDefault();
      var start = editor.selectionStart;
      var end = editor.selectionEnd;
      editor.setRangeText('    ', start, end, 'end');
      refreshLineNumbers();
    }
    if (event.key === 'Enter' && (event.ctrlKey || event.metaKey)) {
      event.preventDefault();
      submitCode();
    }
  });

  function escapeHtml(text) {
    return String(text == null ? '' : text)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function postJson(url, payload) {
    return fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': config.csrfToken
      },
      body: JSON.stringify(payload)
    }).then(function (response) {
      return response.json().then(function (data) {
        return { ok: response.ok, data: data };
      });
    });
  }

  function showMessage(html) {
    resultBox.innerHTML = '<div class="card">' + html + '</div>';
  }

  var runBtn = document.getElementById('run-btn');
  runBtn.addEventListener('click', function () {
    runBtn.disabled = true;
    showMessage('<p class="muted">Running...</p>');
    postJson(config.runUrl, {
      code: editor.value,
      stdin: document.getElementById('custom-input').value
    }).then(function (result) {
      runBtn.disabled = false;
      var data = result.data;
      if (!result.ok) {
        showMessage('<p class="verdict verdict-runtime_error">' +
          escapeHtml(data.error || 'Something went wrong.') + '</p>');
        return;
      }
      var html = '<h3>Run result <span class="muted small">(' +
        data.runtime_ms + ' ms, not graded)</span></h3>';
      if (data.message && data.status !== 'ok') {
        html += '<p class="verdict verdict-runtime_error">' +
          escapeHtml(data.message) + '</p>';
      }
      html += '<p class="small muted">Output</p><pre class="code">' +
        escapeHtml(data.stdout || '(no output)') + '</pre>';
      if (data.stderr && data.status === 'error') {
        html += '<p class="small muted">Error</p><pre class="code">' +
          escapeHtml(data.stderr) + '</pre>';
      }
      showMessage(html);
    }).catch(function () {
      runBtn.disabled = false;
      showMessage('<p class="verdict verdict-runtime_error">Network error. Try again.</p>');
    });
  });

  var submitBtn = document.getElementById('submit-btn');
  function submitCode() {
    submitBtn.disabled = true;
    showMessage('<p class="muted">Grading against sample and hidden tests...</p>');
    postJson(config.submitUrl, { code: editor.value }).then(function (result) {
      submitBtn.disabled = false;
      var data = result.data;
      if (!result.ok) {
        showMessage('<p class="verdict verdict-runtime_error">' +
          escapeHtml(data.error || 'Something went wrong.') + '</p>');
        return;
      }
      var html = '<h3><span class="verdict verdict-' + data.verdict + '">' +
        escapeHtml(data.verdict_display) + '</span></h3>';
      html += '<p>Score <strong>' + data.score + ' / ' + data.points +
        '</strong> · Tests passed ' + data.tests_passed + '/' + data.tests_total +
        ' · ' + data.runtime_ms + ' ms</p>';
      if (data.message) html += '<p class="muted">' + escapeHtml(data.message) + '</p>';
      var sampleNumber = 0;
      var hiddenNumber = 0;
      data.tests.forEach(function (test) {
        var label;
        if (test.sample) { sampleNumber++; label = 'Sample test ' + sampleNumber; }
        else { hiddenNumber++; label = 'Hidden test ' + hiddenNumber; }
        html += '<div class="test-result ' + (test.passed ? 'pass' : 'fail') + '">' +
          '<strong>' + label + '</strong> — ' + (test.passed ? 'Passed' : 'Failed');
        if (test.sample && !test.passed) {
          html += '<div class="grid-2">' +
            '<div><p class="small muted">Input</p><pre class="code">' + escapeHtml(test.stdin) + '</pre></div>' +
            '<div><p class="small muted">Expected</p><pre class="code">' + escapeHtml(test.expected) + '</pre></div>' +
            '<div><p class="small muted">Your output</p><pre class="code">' + escapeHtml(test.actual) + '</pre></div>' +
            (test.stderr ? '<div><p class="small muted">Error</p><pre class="code">' + escapeHtml(test.stderr) + '</pre></div>' : '') +
            '</div>';
        }
        if (!test.sample) {
          html += '<p class="small muted">Hidden test data is not shown.</p>';
        }
        html += '</div>';
      });
      html += '<p class="small muted">The commented solution below is now unlocked. ' +
        'Reload the page if the button still looks locked.</p>';
      showMessage(html);
    }).catch(function () {
      submitBtn.disabled = false;
      showMessage('<p class="verdict verdict-runtime_error">Network error. Try again.</p>');
    });
  }
  submitBtn.addEventListener('click', submitCode);

  document.querySelectorAll('.hint-btn').forEach(function (button) {
    button.addEventListener('click', function () {
      var index = button.getAttribute('data-index');
      var url = config.hintUrlTemplate.replace(/\/0\/$/, '/' + index + '/');
      postJson(url, {}).then(function (result) {
        if (result.ok) {
          document.getElementById('hint-' + index).innerHTML =
            '<strong>Hint ' + (Number(index) + 1) + ':</strong> ' +
            escapeHtml(result.data.text);
        }
      });
    });
  });

  var solutionBtn = document.getElementById('solution-btn');
  if (solutionBtn) {
    solutionBtn.addEventListener('click', function () {
      solutionBtn.disabled = true;
      fetch(config.solutionUrl).then(function (response) {
        return response.json().then(function (data) {
          return { ok: response.ok, data: data };
        });
      }).then(function (result) {
        var box = document.getElementById('solution-box');
        if (!result.ok) {
          box.innerHTML = '<p class="verdict verdict-runtime_error">' +
            escapeHtml(result.data.error || 'Solution is locked.') + '</p>';
          solutionBtn.disabled = false;
          return;
        }
        var html = '';
        if (result.data.explanation) {
          html += '<h3>How it works</h3><p>' +
            escapeHtml(result.data.explanation).replace(/\n/g, '<br>') + '</p>';
        }
        html += '<h3>Solution with comments</h3><pre class="code">' +
          escapeHtml(result.data.solution_code) + '</pre>';
        box.innerHTML = html;
        solutionBtn.style.display = 'none';
      }).catch(function () {
        solutionBtn.disabled = false;
      });
    });
  }
})();
