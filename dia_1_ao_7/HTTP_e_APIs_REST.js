// METODOS HTTP
// GET | CONSULTA | LISTAR LINKS 
// POST | CRIAR | CRIAR LINK 
// PUT | SUBSTITUIR | ATUALIZAR CADASTRO COMPLETO
// PATCH | ATUALIZAR PARCIALMENTE | ALTERAR NOME 
// DELETE | EXCLUIR | REMOVER LINK

// EXEMPLOS PRO EXERCICIO LINKFORGE:
// GET /api/links 
// POST /api/links 
// GET /api/links/15
// PACTH /api/links/15
// DELETE /api/links/15

// STATUS CODES
// 200 - ok
// 201 - Created
// 204 - No content 
// 400 - Bad Request
// 401 - Unauthorized
// 403 - Forbidden
// 404 - Not Found
// 409 - Conflict
// 422 - Unprocessable Content
// 500 - Internal Server Error

// JSON 
// O Json e o formato de comunicacao das APIs
// {
//   "id": 15,
//   "original_url": "https://example.com",
//   "short_code": "gustadev",
//   "clicks": 120
// }
// Apos voltar o backend o react recebe esses dados e decide como apresenta-los visualmente