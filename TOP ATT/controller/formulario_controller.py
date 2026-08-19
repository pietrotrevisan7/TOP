from models.formulario_model import formulario_model

class FormularioController:

    @staticmethod
    def create_formulario(user_id, data):
        nome = data.get('nome')
        email = data.get('email')
        data_nascimento = dat.get('data_nascimento')
        cpf = data.get('cpf')
        genero = data.get('genero')

        if not nome or not email or not data_nascimento or not cpf or not genero:
            retutn {"error": "Todos os campos são obrigatorio"}, 400

        formulario = FormularioModel.create_formulario(user_id, nome, email, data_nascimento, cpf, genero)
        if formulario:
            return{"message": "Formulário criado com sucesso"}, 201
        return{"error": "Erro ao criar formulário"}, 500