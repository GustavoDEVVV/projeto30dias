// O metodo finally()

// Ele é executado quando a Promise termina, independentemente de ter dado certo ou errado.

// Imagine uma tela que mostra um carregamento enquanto busca informações. Você precisa esconder esse carregamento quando a operação terminar, seja com sucesso ou falha.
// const buscarUsuario = new Promise((resolve, reject) => {
//     const sucesso = true;

//     if (sucesso) {
//         resolve("Usuário encontrado!");
//     } else {
//         reject("Erro ao buscar usuário.");
//     }
// });

// buscarUsuario
//     .then((resultado) => {
//         console.log(resultado);
//     })
//     .catch((erro) => {
//         console.error(erro);
//     })
//     .finally(() => {
//         console.log("Operação finalizada!");
//     });

// O finally nao troca o cath e then. Ele e um complemento dos dois, serve pra executar uma acao ao final, independentemente do resultado 

