// 移动端导航切换
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      links.classList.toggle('open');
    });
  }

  // 根据当前路径高亮导航项
  var path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href === path) a.classList.add('active');
  });

  // Contact 表单：使用 Netlify Forms。
  // 部署到 Netlify 后，<form data-netlify="true"> 会被自动识别，
  // 提交后跳转到 action 指定的 /thank-you.html，数据进 Netlify 后台。
  // 本地预览（python http.server）不会真正提交，属正常现象。
})();
