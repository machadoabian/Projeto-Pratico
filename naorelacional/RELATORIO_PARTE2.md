A segunda parte do projeto tem como objetivo fazer o mapeameto do banco de dados relacional da universidade para um banco de dados não relacional utilizando MongoDB e fazer um CRUD de 4 tabelas: usuário, estudante, curso e vínculo.

O MongoDB é um banco de dados NoSQL que é orientado a documentos, e ao invés de utilizar tabelas, como o PostgresSQL faz, ele armazena as informações em arquivos BSON, que é similar a JSON. Tais documentos são agrupados em coleções, que são como tabelas de um banco relacional. Uma das vantagens de utilizar esse BD é a flexibilidade na representação dos dados. As tabelas do SQL viraram coleções no NoSQL.

Como no MongoDB não existem chaves estrangeiras, ao contrário do Postgres, os relacionamentos foram representados usando identificadores dos documentos relacionados. Um documento da coleção "estudante" pode armazenar o CPF de um documento da coleção "usuário", assim como algum da coleção "vínculo". No PostgreSQL, as chaves primárias garantem que cada registro possua um identificador único.

No MongoDB, todos os documentos possuem automaticamente o campo _id, que identifica cada documento dentro da coleção. Entretanto, como o projeto precisava preservar os identificadores do banco original, foram criados índices únicos para campos como:

- CPF do usuário;
- Matrícula do estudante
- Identificador do curso
- Identificador do vínculo
- Matrícula do professor

Também foram criados índices compostos para garantir a unicidade de combinações de campos, como os dados utilizados para identificar um curso. Esses índices impedem a inserção de documentos que violem as regras de unicidade estabelecidas.

Para garantir que os documentos armazenados respeitem os tipos e formatos definidos, foram utilizados validadores com JSON Schema. Esses validadores especificam quais campos são obrigatórios, quais tipos de dados são aceitos e quais limites devem ser respeitados. A validação foi configurada com:

- validationLevel: strict: aplica a validação aos documentos inseridos ou atualizados
- validationAction: error: impede operações que tentem armazenar documentos inválidos

Dessa forma, o próprio MongoDB ajuda a impedir a gravação de dados que não estejam de acordo com as regras estabelecidas.

A aplicação foi desenvolvida em Python utilizando a biblioteca PyMongo, responsável pela comunicação entre o programa e o MongoDB. O código foi organizado em módulos para separar as responsabilidades e facilitar a manutenção. Também foi utilizado o arquivo .env para armazenar informações de configuração da conexão, evitando deixar credenciais diretamente no código-fonte. A aplicação realiza operações CRUD para quatro estruturas: usuário, estudante, vínculo e curso.

CRUD DE USUÁRIO:

- Criar: inserir um novo usuário na coleção.
- Listar: listar ou localizar os usuários cadastrados.
- Atualizar: modificar informações de um usuário existente, preservando o CPF como identificador.
- Deletar: remover um usuário da coleção, tratando previamente as referências ao seu CPF nas coleções de estudante e professor.

Os campos de e-mail e telefone podem armazenar listas de valores, permitindo que um usuário possua mais de um contato.

CRUD DE ESTUDANTE:

- Criar: cadastrar um estudante, verificando se o usuário associado já existe.
- Listar: visualizar os estudantes cadastrados.
- Atualizar: modificar informações acadêmicas permitidas, sem alterar a matrícula.
- Deletar: remover um estudante da coleção.

A matrícula funciona como identificador do estudante, enquanto o CPF permite relacioná-lo a um documento da coleção "usuário".

CRUD DE CURSO:

- Criar: inserir um novo curso, gerando automaticamente seu identificador.
- Listar: listar os cursos cadastrados.
- Atualizar: modificar informações do curso, preservando seu identificador.
- Deletar: remover um curso existente, tratando as referências ao seu identificador nos documentos da coleção vinculo.

Também foi criada uma restrição de unicidade para impedir o cadastro duplicado de cursos com a mesma combinação de nome, turno, campus e nível.

CRUD DE VÍNCULO:

- Criar: cadastrar um vínculo após verificar a existência do estudante e do curso.
- Listar: visualizar os vínculos cadastrados.
- Atualizar: modificar informações permitidas, como o status do vínculo.
- Deletar: remover um vínculo existente.

Os status utilizados incluem Ativo, Cancelada, Formando e Graduado. Para gerar identificadores próprios para os vínculos, foi implementado um mecanismo de contadores utilizando a coleção contadores e a operação de atualização atômica do MongoDB.

Para facilitar o desenvolvimento, o código foi separado em módulos, evitando concentrar todas as funcionalidades em um único arquivo. A organização permite separar tarefas como:

- Conexão com o banco de dados;
- Criação das coleções;
- Criação dos índices;
- Criação dos validadores;
- Implementação das operações CRUD;
- Execução do menu principal da aplicação.

Na inicialização do programa, são realizados os testes de conexão e os procedimentos necessários para preparar as coleções, os índices e os validadores.

Após a implementação, foram realizados testes para verificar o funcionamento das operações CRUD e das restrições estabelecidas. Os testes envolveram a criação de documentos, a consulta dos registros inseridos, a atualização de informações e a exclusão de documentos. Também foram testadas situações relacionadas à integridade dos dados, como a tentativa de criar um estudante sem um usuário correspondente ou um vínculo sem estudante ou curso existente. Os testes permitiram verificar se a aplicação estava realizando corretamente as operações solicitadas e se as regras de validação estavam sendo respeitadas.

A segunda parte do trabalho permitiu aplicar os conceitos de bancos de dados não relacionais por meio do mapeamento de um modelo relacional para o MongoDB. Foram representadas as estruturas do banco original em coleções, implementadas regras para preservar as principais restrições dos dados e desenvolvida uma aplicação em Python para realizar operações CRUD nas quatro estruturas solicitadas. O desenvolvimento também permitiu compreender as diferenças entre bancos relacionais e não relacionais, especialmente na representação de relacionamentos, na validação dos documentos e na organização dos dados.