// O ÚNICO arquivo que se edita para cada cliente. Trocou nome curto ou logo? Rode: node gerar.js
window.CLIENTE={
  curto:'OSELIA',              // nome esculpido na seda: até 9 letras, sem acento e sem espaço
  completo:'Oselia Med Spa',   // nome inteiro: menu, título da aba e rodapé
  logo:'',                     // opcional: arquivo dentro desta pasta, ex. 'logo.svg'. Vai no menu e no rodapé
  logoNaSeda:false,            // true = esculpe o logo na seda no lugar do nome (use logo com fundo transparente)
  fone:'(407) 555-0142',       // telefone para o botão de ligar
  whatsapp:'',                 // só números, com o código do país. Vazio = a pessoa escolhe para quem mandar
  cidade:'',                   // ex. 'Orlando, FL'. Vazio = não aparece
  tratamentos:['Facials','Laser','Injectables','Body'],// de 3 a 4
  promessas:[                  // de 3 a 5, curtas. Só troque por promessa que o cliente confirmou
    'A plan made for you',
    'Unhurried visits',
    'Private rooms',
    'Clear prices before we start'
  ]
};
