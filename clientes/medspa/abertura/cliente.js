// O ÚNICO arquivo que se edita para cada cliente. Depois rode: node gerar.js
window.CLIENTE={
  curto:'OSELIA',              // nome gigante da capa e do rodapé: até 14 letras, pode ter espaço e acento
  completo:'Oselia Med Spa',   // nome inteiro: menu, título da aba e rodapé
  logo:'',                     // opcional: arquivo dentro desta pasta, ex. 'logo.svg' (fundo transparente). Vai no menu
  logoNaCapa:false,            // true = o logo entra gigante na capa no lugar do nome. Precisa ser claro: o fundo é escuro
  fone:'(407) 555-0142',       // telefone para o botão de ligar
  whatsapp:'',                 // só números, com o código do país. Vazio = a pessoa escolhe para quem mandar
  cidade:'',                   // ex. 'Orlando, FL'. Vazio = não aparece
  // de 3 a 5. Facials, Laser, Injectables e Body já têm foto e texto. Outro: {nome:'Brows',texto:'...',foto:'fotos/brows.webp'}
  tratamentos:['Facials','Laser','Injectables','Body'],
  promessas:[                  // de 3 a 5, curtas. Só troque por promessa que o cliente confirmou
    'A plan made for you',
    'Unhurried visits',
    'Private rooms',
    'Clear prices before we start'
  ]
};
