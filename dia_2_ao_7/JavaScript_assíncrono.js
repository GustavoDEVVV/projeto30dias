// promise - Uma promise representa uma operação que ainda não terminou, mas que produzirá um resultado ou uma falha no futuro

// Existem 3 estados:
// Pending - Aguarda o resultado
// Fulfilled - Concluida
// Rejected - Operação falhou

// Uma Promise possui três estados possíveis:
// Estado	- Significado
// pending	- Pendente
// fulfilled -	Resolvida com sucesso
// rejected -	Rejeitada

// const minhaPromise = new Promise((resolve, reject) => {
//   const sucesso = true;

//   if (sucesso) {
//     resolve("Operação realizada!");
//   } else {
//     reject("Algo deu errado.");
//   }
// });

// minhaPromise
//   .then((resultado) => {
//     console.log(resultado);
//   })
//   .catch((erro) => {
//     console.error(erro);
//   });

// O que são resolve e reject?
// - resolve() informa que a operação foi concluída com sucesso.
// - reject() informa que a operação falhou.
// - .then() recebe o resultado de sucesso.
// - .catch() trata uma rejeição.

const verificarUsuario = new Promise((resolve, reject) => {
  const usuarioExiste = true;

  if (usuarioExiste) {
    resolve("Usuario encontrado!");
  } else {
    reject("Algo deu encontrado");
  }
});

verificarUsuario
  .then((usuarioExiste) => {
    console.log(usuarioExiste);
  })
  .catch((erro) => {
    console.error(erro);
});
