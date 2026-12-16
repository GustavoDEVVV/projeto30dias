// promise - Uma promise representa uma operação que ainda não terminou, mas que produzirá um resultado ou uma falha no futuro

// Existem 3 estados:
// Pending - Aguarda o resultado
// Fulfilled - Concluida
// Rejected - Operação falhou

const BuscarUsuario = () => {
    return new promise((resolve, Rejected) =>{
        const usuario = {
            id: 1;
            nome: "gustavo";
        };

        if (usuario){
            resolve(usuario);
        }else{
            rejected("Usuario encontrado");
        }
    });
};

BuscarUsuario()
    .then(usuario => console.log(usuario)) //resolve() entrega o resultado positivo
    .then(erro => console.error(erro)) //enquanto reject() representa uma falha

//-------------------------------------------------------------------------------------

// Async/Await - O await aguarda a reslução da promise dentro d uma função assincrona.
// importante: Ele não bloqueia toda a aplicação. Ele suspende a execução daquela função assicrona até a promise resolver

async function carregarUsuario() {
    try{
        const usuario = await BuscarUsuario();
        console.log(usuario);
    } catch (erro) {
        console.log(erro);
    }
}

carregarUsuario();

//-------------------------------------------------------------------------------------

// Fetch API

async function BuscarUsuario() {
    try{
        const resposta = await fetch(
            "https://jsonplaceholder.typicode.com/users"
        );

    if (!resposta.ok){
        throw new Error("Erro ao buscar user");
    }

    const dados = await resposta.json();

    console.log(dados);
    }catch (erro){
        console.error(erro.message);
    }
}

BuscarUsuario()

// Observe 3 coisas:

// fetch() - realiza uma requisição https
// resposta.json() - transforma o corpo da resposta em um objeto JavaScript
// resposta.ok - permite verificar se o status HTTP indica sucesso

// Um detalhe importante é que o fetch() normalmente não lança uma exceção apenas porque recebeu um HTTP 404 ou 500. Por isso precisamos verificar response.ok

//-------------------------------------------------------------------------------------

// Promise.all

const [usuario, links, estatisticas] = await Promise.all([
    BuscarUsuario(),
    buscarLinks(),
    buscarEstatisticas()
]);

// As operações são iniciadas em conjunto, e o resultado é disponibilizado quando todas são concluidas.

// Se uma promise rejeitar, Promise.all() rejeita também.