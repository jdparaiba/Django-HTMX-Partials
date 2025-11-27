from django.shortcuts import render

#Estado simples (em produção seria um DB ou cache)
interaction_count = 0

def home(request):
    """
    VIEW PRINCIPAL: Renderiza a página completa
    """
    global interaction_count
    context = {'count': interaction_count}
    #Renderiza o template COMPLETO (index.html)
    return render(request,'core/index.html',context)

def partial_contador(request):
    """
    VIEW PARCIAL 1: Incrementa o contador e retorna o partial
    Esta view só é chamada pelo hx-post
    """

    global interaction_count
    if request.method == "POST":
        interaction_count += 1

    #Renderiza APENAS o template parcial do contador
    return render(request,'core/_contador_partial.html',{'count': interaction_count})

def partial_feedback(request):
    """
    VIEW PARCIAL 2: Processa o input e retorna o partial de feedback
    Esta view só é chamada pelo hx-get
    """
    #HTML envia o valor do input como um parâmetro GET
    user_input = request.GET.get('texto','')

    if len(user_input) > 0:
        message = f'✅ Texto recebido com **{len(user_input)}** caracteres.'
    else:
        message = 'Aguardando digitação...'

    #Renderiza APENAS o template parcial de feedback
    return render(request, 'core/_feedback_partial.html',{'message': message})