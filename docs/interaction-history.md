# Histórico de interações

`GET /interactions` requer o token bearer e retorna apenas eventos cujo `usuario_id` corresponde ao usuário autenticado. Aceita `limit` (1–100, padrão 20) e `offset` (padrão 0), ordena por data decrescente e inclui título/categoria do curso quando ainda disponível.

O frontend exibe tipo, curso e data local formatada em `pt-BR`, com paginação incremental e estados não autenticado, carregamento, erro e vazio. Nenhum ID ou evento de outra conta é aceito como filtro do cliente.
