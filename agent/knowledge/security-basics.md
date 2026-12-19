# Conceitos Basicos de Seguranca

Anotacoes basicas que o agente usa para analisar problemas de seguranca.

## Conceitos principais

- **Vulnerabilidade**: uma falha ou brecha no codigo, configuracao ou sistema que pode ser explorada.
- **Ameaca**: qualquer coisa ou pessoa que pode tentar explorar uma vulnerabilidade.
- **Risco**: a chance de uma ameaca explorar uma vulnerabilidade e causar algum prejuizo.

## Triade CID

- **Confidencialidade**: garantir que so quem tem permissao consiga ver a informacao.
- **Integridade**: garantir que os dados nao sejam alterados sem permissao.
- **Disponibilidade**: garantir que o sistema e os dados funcionem quando forem necessarios.

## Boas praticas

- Nunca confiar no que o usuario digita sem validar antes.
- Usar consultas parametrizadas no banco de dados para evitar SQL Injection.
- Dar apenas as permissoes necessarias para cada usuario ou servico.
- Manter sistemas e bibliotecas sempre atualizados.
- Nao deixar senhas ou chaves direto no codigo.
