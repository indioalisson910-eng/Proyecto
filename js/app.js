/* Scripts clásicos compatibles con file://: sin módulos ni peticiones de red. */
(() => {
  'use strict';
  const select = (selector) => document.querySelector(selector);
  const themeToggle = select('#theme-toggle');
  themeToggle.hidden = false;
  themeToggle.addEventListener('click', () => {
    const dark = themeToggle.getAttribute('aria-pressed') !== 'true';
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    themeToggle.setAttribute('aria-pressed', String(dark));
  });
  const menu = select('#menu');
  const menuToggle = select('.menu-toggle');
  const closeMenu = () => {
    menu.classList.remove('is-open');
    menuToggle.setAttribute('aria-expanded', 'false');
  };
  menuToggle.addEventListener('click', () => {
    const open = menu.classList.toggle('is-open');
    menuToggle.setAttribute('aria-expanded', String(open));
  });
  menu.addEventListener('click', (event) => {
    const link = event.target.closest('a');
    if (!link) return;
    closeMenu();
    const section = select(link.getAttribute('href'));
    if (section) {
      section.setAttribute('tabindex', '-1');
      section.focus({ preventScroll: true });
    }
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menu.classList.contains('is-open')) {
      closeMenu();
      menuToggle.focus();
    }
  });
  const navLinks = [...menu.querySelectorAll('a')];
  const navSections = navLinks.map((link) => select(link.getAttribute('href')));
  let scrollPending = false;
  const updateNavigation = () => {
    const threshold = select('.site-header').offsetHeight + 60;
    let current = navSections[0].id;
    navSections.forEach((section) => {
      if (section.getBoundingClientRect().top <= threshold) current = section.id;
    });
    navLinks.forEach((link) => {
      if (link.hash === `#${current}`) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    select('#back-top').hidden = window.scrollY < 600;
    scrollPending = false;
  };
  window.addEventListener('scroll', () => {
    if (!scrollPending) { scrollPending = true; requestAnimationFrame(updateNavigation); }
  }, { passive: true });
  window.addEventListener('resize', () => { if (window.innerWidth > 1050) closeMenu(); updateNavigation(); });
  updateNavigation();

  const quizQuestions = [
    { question: 'Recibes un mensaje: ganaste un teléfono y debes ingresar tu contraseña. ¿Qué haces?', options: ['Escribo la contraseña para recibir el premio.', 'No entrego datos y verifico el mensaje con un adulto.', 'Reenvío el enlace a mis amigos.'], answer: 1, explanation: 'Un premio inesperado que pide tu contraseña es una señal de engaño. No abras el enlace y verifica por un canal conocido.' },
    { question: 'Una persona te insulta repetidamente en un chat. ¿Cuál es una buena primera decisión?', options: ['Responder con amenazas.', 'Publicar sus datos personales.', 'Hacer una pausa y buscar apoyo sin responder agresivamente.'], answer: 2, explanation: 'No tienes que soportarlo ni resolverlo solo. Evita aumentar el conflicto y acude a un adulto de confianza.' },
    { question: '¿Qué información ayuda a conservar una evidencia?', options: ['Capturas con mensajes, usuario, fecha y hora.', 'Solo el apodo de un amigo que lo vio.', 'Una captura editada para borrar todo el contexto.'], answer: 0, explanation: 'El contexto ayuda a comprender lo ocurrido. Guarda las evidencias en privado y muéstralas a un adulto; no las difundas.' },
    { question: '¿Qué práctica protege mejor tus cuentas?', options: ['Usar tu cumpleaños en todas.', 'Usar claves largas y diferentes, y verificación en dos pasos.', 'Compartir la clave con tu mejor amigo.'], answer: 1, explanation: 'Una contraseña distinta limita el daño si una cuenta se compromete. La verificación en dos pasos añade protección.' },
    { question: 'Crean una cuenta con tu foto y escriben como si fueras tú. ¿Qué riesgo reconoces?', options: ['Una actualización del sistema.', 'Una copia de seguridad.', 'Suplantación de identidad.'], answer: 2, explanation: 'Hacerse pasar por otra persona es suplantación. Conserva evidencias, reporta el perfil y avisa a un adulto y a tus contactos.' },
    { question: 'Un desconocido te ofrece monedas de un juego si instalas un archivo. ¿Qué haces?', options: ['No lo instalo y consulto con un adulto.', 'Desactivo la protección del equipo.', 'Lo instalo porque parece divertido.'], answer: 0, explanation: 'Los archivos que prometen ventajas gratuitas pueden contener malware. Descarga solo desde fuentes oficiales y verifica antes.' },
    { question: 'Ves que humillan a un compañero en un grupo. ¿Cómo puedes ayudar?', options: ['Compartiendo la publicación para que todos la vean.', 'Apoyándolo, sin difundir la burla, y avisando a un adulto.', 'Reaccionando con emojis de risa.'], answer: 1, explanation: 'Como observador puedes frenar la difusión, acompañar a la persona afectada y pedir ayuda.' },
    { question: 'Antes de publicar una foto con tus compañeros, ¿qué conviene hacer?', options: ['Publicarla con la dirección de sus casas.', 'Etiquetar a todos sin preguntar.', 'Pedir permiso y revisar qué información aparece.'], answer: 2, explanation: 'Respeta la privacidad de los demás. Revisa si se ven ubicaciones, documentos u otros datos personales.' },
    { question: '¿Bloquear y reportar significan lo mismo?', options: ['No: bloquear limita el contacto; reportar avisa a la plataforma.', 'Sí: siempre son exactamente lo mismo.', 'Sí: ambas acciones borran todas las pruebas.'], answer: 0, explanation: 'Son herramientas diferentes. Si es seguro, conserva evidencias antes de usarlas y solicita acompañamiento.' },
    { question: 'Pediste ayuda, pero el acoso continúa. ¿Qué puedes hacer?', options: ['Enfrentarlo en silencio.', 'Volver a pedir apoyo y acudir a otro adulto si es necesario.', 'Entregar tu contraseña para que termine.'], answer: 1, explanation: 'Sigue buscando apoyo. Tus padres, representantes, docentes, DECE y autoridades de la institución pueden acompañarte.' }
  ];
  let quizIndex = 0;
  let quizScore = 0;
  let quizAnswered = false;
  const questionTitle = select('#quiz-question');
  const quizOptions = select('#quiz-options');
  const nextQuiz = select('#quiz-next');
  const restartQuiz = select('#quiz-restart');
  const quizFeedback = select('#quiz-feedback');
  const studyGuides = {
    phishing: { tip: 'Si un mensaje te presiona o pide una clave, haz una pausa y verifica desde la aplicación oficial.', section: '#seguridad', label: 'Repasar enlaces sospechosos y privacidad' },
    support: { tip: 'No respondas con más agresiones. Piensa en un adulto de confianza que pueda acompañarte.', section: '#actuar', label: 'Repasar la ruta de ayuda' },
    evidence: { tip: 'Una evidencia útil muestra qué ocurrió, quién escribió y cuándo. Consérvala en privado si es seguro.', section: '#actuar', label: 'Aprender a guardar evidencias' },
    passwords: { tip: 'Tu clave y tus códigos son privados. Usa una contraseña larga y diferente para cada cuenta.', section: '#seguridad', label: 'Repasar contraseñas seguras' },
    identity: { tip: 'Si un perfil usa el nombre y la foto de alguien para hacerse pasar por esa persona, piensa en suplantación.', section: '#delitos', label: 'Repasar suplantación de identidad' },
    malware: { tip: 'Una promesa de regalos no vuelve seguro un archivo. Revisa su origen antes de instalarlo.', section: '#delitos', label: 'Repasar malware y archivos sospechosos' },
    witness: { tip: 'Puedes ayudar sin reenviar la burla: acompaña a la persona afectada y busca apoyo de un adulto.', section: '#ciberacoso', label: 'Repasar cómo ayudar como observador' },
    privacy: { tip: 'Aunque una cuenta sea privada, alguien puede hacer capturas. Revisa el contenido y pide permiso antes de publicar.', section: '#seguridad', label: 'Repasar privacidad y datos personales' },
    reporting: { tip: 'Bloquear limita el contacto. Reportar informa a la plataforma. Puedes necesitar ambas acciones.', section: '#actuar', label: 'Repasar bloqueo y reporte' },
    harassment: { tip: 'Las burlas o agresiones repetidas en línea pueden ser ciberacoso. No las difundas y pide ayuda.', section: '#ciberacoso', label: 'Repasar las señales del ciberacoso' },
    links: { tip: 'Un destino extraño o un mensaje sin contexto merece una pausa. Verifica antes de abrirlo; un candado no garantiza honestidad.', section: '#seguridad', label: 'Repasar enlaces sospechosos' },
    data: { tip: 'Los documentos y datos privados solo deben usarse con autorización. Protege el acceso y comparte únicamente lo necesario.', section: '#delitos', label: 'Repasar robo de información' }
  };
  const quizGuides = ['phishing', 'support', 'evidence', 'passwords', 'identity', 'malware', 'witness', 'privacy', 'reporting', 'support'];
  const practiceGuides = {
    tf: ['passwords', 'evidence', 'privacy', 'witness', 'links'],
    risk: ['phishing', 'harassment', 'identity', 'links', 'data']
  };
  const showFeedback = (element, correct, explanation, guide) => {
    element.replaceChildren();
    const heading = document.createElement('strong');
    heading.textContent = correct ? '¡Correcto! Bien pensado.' : 'Esta vez no fue la respuesta correcta. Vamos paso a paso.';
    const reason = document.createElement('p');
    reason.textContent = explanation;
    element.append(heading, reason);
    element.className = `feedback ${correct ? 'success' : 'error'}`;
    if (!correct && guide) {
      const panel = document.createElement('div');
      panel.className = 'learning-tip';
      const label = document.createElement('strong');
      label.textContent = 'Una pista para la próxima vez';
      const tip = document.createElement('p');
      tip.textContent = guide.tip;
      const reassurance = document.createElement('p');
      reassurance.textContent = 'Equivocarte forma parte de aprender. Puedes repasar y continuar a tu ritmo.';
      const link = document.createElement('a');
      link.className = 'text-link';
      link.href = guide.section;
      link.textContent = `${guide.label} →`;
      panel.append(label, tip, reassurance, link);
      element.append(panel);
    }
  };
  const clearFeedback = (element) => { element.textContent = ''; element.className = 'feedback'; };
  const renderQuiz = (focus = false) => {
    quizAnswered = false;
    const item = quizQuestions[quizIndex];
    select('#quiz-count').textContent = `Pregunta ${quizIndex + 1} de ${quizQuestions.length}`;
    select('#quiz-score').textContent = `${quizScore} ${quizScore === 1 ? 'acierto' : 'aciertos'}`;
    select('#quiz-progress').value = quizIndex;
    questionTitle.textContent = item.question;
    quizOptions.replaceChildren();
    clearFeedback(quizFeedback);
    nextQuiz.hidden = true;
    restartQuiz.hidden = true;
    item.options.forEach((text, index) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'answer-option';
      const letter = document.createElement('span');
      letter.className = 'option-letter';
      letter.textContent = String.fromCharCode(65 + index);
      letter.setAttribute('aria-hidden', 'true');
      const label = document.createElement('span');
      label.textContent = text;
      button.append(letter, label);
      button.addEventListener('click', () => {
        if (quizAnswered) return;
        quizAnswered = true;
        const correct = index === item.answer;
        if (correct) quizScore += 1;
        [...quizOptions.children].forEach((option, optionIndex) => {
          option.disabled = true;
          if (optionIndex === item.answer) option.classList.add('correct');
          else if (optionIndex === index) option.classList.add('incorrect');
        });
        showFeedback(quizFeedback, correct, `La respuesta correcta es: ${item.options[item.answer]} ${item.explanation}`, studyGuides[quizGuides[quizIndex]]);
        select('#quiz-score').textContent = `${quizScore} ${quizScore === 1 ? 'acierto' : 'aciertos'}`;
        select('#quiz-progress').value = quizIndex + 1;
        nextQuiz.textContent = quizIndex === quizQuestions.length - 1 ? 'Ver mi resultado →' : 'Siguiente pregunta →';
        nextQuiz.hidden = false;
      });
      quizOptions.append(button);
    });
    if (focus) questionTitle.focus({ preventScroll: true });
  };
  nextQuiz.addEventListener('click', () => {
    if (!quizAnswered) return;
    quizIndex += 1;
    if (quizIndex < quizQuestions.length) { renderQuiz(true); return; }
    questionTitle.textContent = `Resultado: ${quizScore} de ${quizQuestions.length}`;
    quizOptions.replaceChildren();
    select('#quiz-count').textContent = 'Reto completado';
    quizFeedback.className = 'feedback';
    quizFeedback.textContent = quizScore >= 8 ? '¡Excelente! Conoces buenas prácticas de seguridad digital.' : quizScore >= 5 ? '¡Buen trabajo! Puedes seguir aprendiendo.' : 'Revisa nuevamente las recomendaciones de seguridad.';
    nextQuiz.hidden = true;
    restartQuiz.hidden = false;
    quizAnswered = false;
    if (quizScore < 8) quizFeedback.append(document.createTextNode(' Cada intento te ayuda a mejorar. Repasa las pistas y vuelve a intentarlo cuando quieras.'));
    questionTitle.focus({ preventScroll: true });
  });
  restartQuiz.addEventListener('click', () => { quizIndex = 0; quizScore = 0; renderQuiz(true); });
  renderQuiz();

  // Motor compartido por las actividades breves; estado solo en memoria.
  function createPractice(prefix, items, choices) {
    let index = 0;
    let score = 0;
    let answered = false;
    let finished = false;
    const title = select(`#${prefix}-question`);
    const options = select(`#${prefix}-options`);
    const feedback = select(`#${prefix}-feedback`);
    const next = select(`#${prefix}-next`);
    const counter = select(`#${prefix}-count`);
    const render = (focus = false) => {
      answered = false;
      finished = false;
      title.textContent = items[index].question;
      counter.textContent = `${index + 1} de ${items.length} · ${score} aciertos`;
      options.replaceChildren();
      clearFeedback(feedback);
      next.hidden = true;
      choices.forEach((choice) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'button secondary';
        button.textContent = choice.label;
        button.addEventListener('click', () => {
          if (answered) return;
          answered = true;
          const correct = choice.value === items[index].answer;
          if (correct) score += 1;
          [...options.children].forEach((option, choiceIndex) => {
            option.disabled = true;
            if (choices[choiceIndex].value === items[index].answer) option.classList.add('correct');
            else if (option === button) option.classList.add('incorrect');
          });
          const right = choices.find((candidate) => candidate.value === items[index].answer).label;
          showFeedback(feedback, correct, `Respuesta: ${right}. ${items[index].explanation}`, studyGuides[practiceGuides[prefix][index]]);
          counter.textContent = `${index + 1} de ${items.length} · ${score} aciertos`;
          next.textContent = index === items.length - 1 ? 'Ver resultado →' : 'Siguiente →';
          next.hidden = false;
        });
        options.append(button);
      });
      if (focus) title.focus({ preventScroll: true });
    };
    next.addEventListener('click', () => {
      if (finished) { index = 0; score = 0; render(true); return; }
      if (!answered) return;
      index += 1;
      if (index < items.length) { render(true); return; }
      finished = true;
      title.textContent = `Resultado: ${score} de ${items.length}`;
      counter.textContent = 'Actividad completada';
      options.replaceChildren();
      feedback.className = 'feedback';
      feedback.textContent = score === items.length ? '¡Muy bien! Has reconocido todas las situaciones.' : 'Cada intento cuenta. Repasa las explicaciones y vuelve a practicar.';
      next.textContent = 'Volver a intentarlo ↻';
      title.focus({ preventScroll: true });
    });
    render();
  }
  createPractice('tf', [
    { question: 'Compartir mi contraseña con mi mejor amigo es seguro.', answer: false, explanation: 'Las contraseñas son privadas. Puedes cuidar una amistad sin compartir el acceso a tus cuentas.' },
    { question: 'Debo guardar evidencias antes de bloquear a una persona que me acosa, si puedo hacerlo sin ponerme en riesgo.', answer: true, explanation: 'Las capturas con contexto ayudan a explicar lo ocurrido a un adulto y a reportarlo.' },
    { question: 'Una cuenta privada impide que alguien haga capturas de mis publicaciones.', answer: false, explanation: 'La privacidad limita quién ve el contenido, pero alguien todavía puede copiarlo o reenviarlo.' },
    { question: 'Si veo ciberacoso, puedo apoyar sin compartir las burlas.', answer: true, explanation: 'Acompañar, reportar y avisar a un adulto ayuda a detener la difusión.' },
    { question: 'Un candado en una página demuestra que cualquier premio que ofrece es real.', answer: false, explanation: 'Una conexión cifrada no garantiza que quien administra la página sea honesto.' }
  ], [{ label: 'Verdadero', value: true }, { label: 'Falso', value: false }]);
  createPractice('risk', [
    { question: 'Un correo imita a tu juego favorito y pide tu contraseña para evitar que cierren tu cuenta.', answer: 'phishing', explanation: 'Imita un servicio y utiliza urgencia para conseguir tus datos.' },
    { question: 'En un grupo publican insultos y burlas contra una compañera todos los días.', answer: 'ciberacoso', explanation: 'La humillación repetida en un entorno digital es ciberacoso.' },
    { question: 'Alguien crea un perfil con tu nombre y fotografía para hacerse pasar por ti.', answer: 'suplantacion', explanation: 'Utiliza tu identidad para que los demás crean que eres tú.' },
    { question: 'Un mensaje solo dice “mira esto” y contiene una dirección extraña cuyo destino desconoces.', answer: 'enlace', explanation: 'No hay contexto ni un destino confiable. No lo abras; verifica con el remitente por otro medio.' },
    { question: 'Una persona copia tus documentos privados de una cuenta sin tu permiso.', answer: 'robo', explanation: 'Obtener información privada sin autorización es robo de información.' }
  ], [{ label: 'Phishing', value: 'phishing' }, { label: 'Ciberacoso', value: 'ciberacoso' }, { label: 'Suplantación', value: 'suplantacion' }, { label: 'Enlace sospechoso', value: 'enlace' }, { label: 'Robo de información', value: 'robo' }]);

  document.querySelectorAll('[data-checklist]').forEach((list, listIndex) => {
    const checkboxes = [...list.querySelectorAll('input')];
    const update = () => {
      const completed = checkboxes.filter((box) => box.checked).length;
      const message = listIndex === 0 ? 'preguntas revisadas' : 'medidas revisadas';
      list.querySelector('.checklist-status').textContent = `${completed} de ${checkboxes.length} ${message}.${completed === checkboxes.length ? (listIndex === 0 ? ' Ahora decide si es adecuado publicar.' : ' Sigue revisando tus hábitos con regularidad.') : ''}`;
    };
    checkboxes.forEach((checkbox) => { checkbox.checked = false; checkbox.addEventListener('change', update); });
    list.querySelector('.checklist-reset').addEventListener('click', () => { checkboxes.forEach((checkbox) => { checkbox.checked = false; }); update(); });
    update();
  });
  const printDetails = [...document.querySelectorAll('#actuar details')];
  let printStates = [];
  window.addEventListener('beforeprint', () => { printStates = printDetails.map((detail) => detail.open); printDetails.forEach((detail) => { detail.open = true; }); });
  window.addEventListener('afterprint', () => { printDetails.forEach((detail, index) => { detail.open = printStates[index] ?? false; }); });
  select('#print-guide').addEventListener('click', () => window.print());
})();
