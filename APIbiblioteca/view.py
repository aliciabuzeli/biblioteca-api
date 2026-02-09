from flask import Flask, jsonify, request
from main import app, con

@app.route('/livros', methods=['GET'])

def livros():
    try:
        cursor = con.cursor()
        cursor.execute("SELECT id_livros, titulo, autor, ano_publicacao FROM LIVROS")
        livros = cursor.fetchall()
        livros_list = []
        for livro in livros:
            livros_list.append({
                'id_livros': livro[0],
                'titulo': livro[1],
                'autor': livro[2],
                'ano_publicacao': livro[3]
            })
        return jsonify(mensagem='Lista de livros', livros=livros_list)

    except Exception as e:
        return jsonify(mensagem=f'Erro ao consultar Banco de dados: {e}'), 500
    finally:
        cursor.close()


@app.route('/criar_livros', methods=['POST'])
def criar_livros():
    dados = request.get_json()

    titulo = dados.get('titulo')
    autor = dados.get('autor')
    ano_publicacao = dados.get('ano_publicacao')

    try:
        cursor = con.cursor()
        cursor.execute("select 1 from livros where titulo = ?", (titulo,))
        if cursor.fetchone():
            return jsonify({"error": "Livro já cadastrado!"}),400
        cursor.execute("INSERT INTO LIVROS (titulo, autor, ano_publicacao) VALUES(?, ?, ?)", (titulo, autor, ano_publicacao))
        con.commit()
        return jsonify({
            'mensagem': 'Livro criado com sucesso!',
            'livro': {
                'titulo': titulo,
                'autor': autor,
                'ano_publicacao': ano_publicacao
            }
        }), 201

    except Exception as e:
        return jsonify(mensagem=f'Erro ao inserir no banco de dados: {e}'), 500
    finally:
        cursor.close()

@app.route('/editar_livros/<int:id>', methods=['PUT'])
def editar_livros(id):

    cursor = con.cursor()
    cursor.execute("SELECT id_livros, titulo, autor, ano_publicacao FROM livros WHERE id_livros = ?", (id,))
    tem_livro = cursor.fetchone()
    if not tem_livro:
        cursor.close()
        return jsonify({"error": "Livro não encontrado!"}), 404

    data = request.get_json()
    titulo = data.get('titulo')
    autor = data.get('autor')
    ano_publicacao = data.get('ano_publicacao')

    cursor.execute("UPDATE livros SET titulo = ?, autor = ?, ano_publicacao = ? WHERE id_livros = ?", (titulo, autor, ano_publicacao, id))
    con.commit()
    cursor.close()

    return jsonify({"mensagem": "Livro atualizado com sucesso!",
                    'livros': {
                        'id_livros': id,
                        'titulo': titulo,
                        'autor': autor,
                        'ano_publicacao': ano_publicacao
                               }
                    })

@app.route('/deletar_livros/<int:id>', methods=['DELETE'])
def deletar_livros(id):
    cursor = con.cursor()
    cursor.execute("SELECT 1 FROM livros WHERE id_livros = ?", (id,))
    if not cursor.fetchone():
        cursor.close()
        return jsonify({"error": "Livro não encontrado!"}), 404

    cursor.execute("DELETE FROM livros WHERE id_livros = ?", (id,))
    con.commit()
    cursor.close()

    return jsonify(
        {"mensagem": "Livro deletado com sucesso!",
         'id_livros': id}

    )

@app.route('/usuarios', methods=['GET'])
def usuarios():
    try:
        cursor = con.cursor()
        cursor.execute("SELECT id_usuario, nome, senha FROM usuarios")
        usuarios = cursor.fetchall()
        usuario_list = []
        for usuarios in usuarios:
            usuario_list.append({
                'id_usuario': usuarios[0],
                'nome': usuarios[1],
                'usuario': usuarios[2],
                'senha': usuarios[3]
            })
        return jsonify(mensagem='Lista de usuarios', usuario=usuario_list)

    except Exception as e:
        return jsonify(mensagem=f'Erro ao consultar Banco de dados: {e}'), 500
    finally:
        cursor.close()



























