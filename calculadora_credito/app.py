import streamlit as st
import math
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Proyecto | Credit Calculator | Calculadora de Credito ",
    page_icon="💰",
    layout="centered"
)

# Inicializar session_state
if 'language' not in st.session_state:
    st.session_state.language = 'Spanish'
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'page1'
if 'loan_data' not in st.session_state:
    st.session_state.loan_data = None
# Diccionario de traducciones
translations = {
    'Spanish': {
        'title': '💰 Calculadora de Crédito',
        'language_label': 'Idioma / Language',
        'page1_title': 'Datos del Préstamo',
        'loan_amount': 'Monto del Préstamo',
        'annual_rate': 'Tasa de Interés Anual (%)',
        'term_years': 'Plazo en Años',
        'calculate': 'Calcular',
        'results': 'Resultados',
        'monthly_payment': 'Cuota Mensual',
        'total_paid': 'Total Pagado',
        'interest_paid': 'Intereses Pagados',
        'summary': 'Resumen',
        'summary_text': 'Pagarás ${total}  en total durante {years}  año(s), de los cuales ${interest}  corresponden a intereses.',
        'view_amortization': 'Ver Tabla de Amortización',
        'back_to_calculator': 'Volver a la Calculadora',
        'amortization_table': 'Tabla de Amortización',
        'table_info_title': '¿Qué significa cada columna de la tabla?',
        'table_info': """
            **Antes de revisar la tabla, aquí te explicamos qué significa cada concepto:**
            
            📅 **Mes**: Es el número de pago que estás realizando. Si tu préstamo es a 5 años, verás 60 meses (pagos).
            
            💰 **Interés Pagado**: Es el dinero que pagas al banco por el "costo" del préstamo. Este monto se calcula sobre el saldo que aún debes. 
            Al inicio pagarás más intereses porque debes más dinero, y con el tiempo este monto irá disminuyendo.
            
            🏦 **Abono al Capital**: Es la parte de tu cuota mensual que realmente reduce lo que debes. Es como "pagar de a poquito" 
            el dinero que te prestaron. Con el tiempo, este monto irá aumentando porque cada vez debes menos intereses.
            
            💵 **Cuota Total**: Es el monto completo que pagas cada mes. Siempre será el mismo (o casi el mismo en el último pago). 
            Esta cuota se divide entre intereses y abono al capital.
            
            📊 **Saldo Pendiente**: Es lo que todavía debes después de cada pago. Al inicio será el monto total del préstamo, 
            y al final debería llegar a $0.00 cuando termines de pagar todo.
            
            **💡 Ejemplo práctico:** Si tu cuota mensual es $1,000, una parte (por ejemplo $400) va a intereses y la otra parte 
            ($600) reduce lo que debes. Con cada pago, el saldo pendiente baja, por lo que los intereses del siguiente mes serán 
            un poco menores y el abono al capital será un poco mayor.
            """,
        'table_detail': 'Detalle mes a mes del pago del préstamo:',
        'download_table': 'Descargar Tabla de Amortización (CSV)',
        'error_invalid': '⚠️ Por favor, ingresa valores válidos (monto y plazo mayores a 0)',
        'year': 'año',
        'years': 'años',
        'month': 'mes',
        'interest_paid_col': 'Interés Pagado',
        'capital_payment_col': 'Abono al Capital',
        'total_payment_col': 'Cuota Total',
        'remaining_balance_col': 'Saldo Pendiente',
        'month_col': 'Mes'
    },
    'English': {
        'title': '💰 Credit Calculator',
        'language_label': 'Language / Idioma',
        'page1_title': 'Loan Information',
        'loan_amount': 'Loan Amount',
        'annual_rate': 'Annual Interest Rate (%)',
        'term_years': 'Term in Years',
        'calculate': 'Calculate',
        'results': 'Results',
        'monthly_payment': 'Monthly Payment',
        'total_paid': 'Total Paid',
        'interest_paid': 'Interest Paid',
        'summary': 'Summary',
        'summary_text': 'You will pay ${total}  in total over {years}  year(s), of which ${interest}  corresponds to interest.',
        'view_amortization': 'View Amortization Table',
        'back_to_calculator': 'Back to Calculator',
        'amortization_table': 'Amortization Table',
        'table_info_title': 'What does each column in the table mean?',
        'table_info': """
            **Before reviewing the table, here we explain what each concept means:**
            
            📅 **Month**: This is the payment number you are making. If your loan is for 5 years, you will see 60 months (payments).
            
            💰 **Interest Paid**: This is the money you pay to the bank as the "cost" of the loan. This amount is calculated on the balance you still owe. 
            At the beginning you will pay more interest because you owe more money, and over time this amount will decrease.
            
            🏦 **Principal Payment**: This is the part of your monthly payment that actually reduces what you owe. It's like "paying little by little" 
            the money you borrowed. Over time, this amount will increase because you owe less interest each time.
            
            💵 **Total Payment**: This is the full amount you pay each month. It will always be the same (or almost the same on the last payment). 
            This payment is divided between interest and principal payment.
            
            📊 **Remaining Balance**: This is what you still owe after each payment. At the beginning it will be the total loan amount, 
            and at the end it should reach $0.00 when you finish paying everything.
            
            **💡 Practical example:** If your monthly payment is $1,000, one part (for example $400) goes to interest and the other part 
            ($600) reduces what you owe. With each payment, the remaining balance decreases, so the interest for the next month will be 
            a little less and the principal payment will be a little more.
            """,
        'table_detail': 'Month-by-month detail of loan payment:',
        'download_table': 'Download Amortization Table (CSV)',
        'error_invalid': '⚠️ Please enter valid values (amount and term greater than 0)',
        'year': 'year',
        'years': 'years',
        'month': 'month',
        'interest_paid_col': 'Interest Paid',
        'capital_payment_col': 'Principal Payment',
        'total_payment_col': 'Total Payment',
        'remaining_balance_col': 'Remaining Balance',
        'month_col': 'Month'
    }
}

# Función para obtener texto traducido
def t(key):
    return translations[st.session_state.language][key]

# Selector de idioma en la barra lateral
with st.sidebar:
    st.session_state.language = st.selectbox(
        t('language_label'),
        ['Spanish', 'English'],
        index=0 if st.session_state.language == 'Spanish' else 1
    )

# Título de la aplicación
st.title(t('title'))
st.markdown("---")

# Función para calcular los resultados
def calcular_credito(monto, tasa_anual, plazo_anios):
    """
    Calcula la cuota mensual, total pagado e intereses pagados
    
    Args:
        monto: Monto del préstamo
        tasa_anual: Tasa de interés anual en porcentaje
        plazo_anios: Plazo en años
    
    Returns:
        tupla: (cuota_mensual, total_pagado, intereses_pagados)
    """
    if monto <= 0 or plazo_anios <= 0:
        return 0, 0, 0
    
    # Convertir tasa anual a mensual (en decimal)
    tasa_mensual = (tasa_anual / 100) / 12
    
    # Número total de pagos
    num_pagos = plazo_anios * 12
    
    # Si la tasa es 0, es un préstamo sin intereses
    if tasa_mensual == 0:
        cuota_mensual = monto / num_pagos
    else:
        # Fórmula de amortización: M = P * [r(1+r)^n] / [(1+r)^n - 1]
        cuota_mensual = monto * (tasa_mensual * (1 + tasa_mensual)**num_pagos) / ((1 + tasa_mensual)**num_pagos - 1)
    
    # Total pagado
    total_pagado = cuota_mensual * num_pagos
    
    # Intereses pagados
    intereses_pagados = total_pagado - monto
    
    return cuota_mensual, total_pagado, intereses_pagados

# Función para generar la tabla de amortización
def generar_tabla_amortizacion(monto, tasa_anual, plazo_anios, cuota_mensual, lang='Spanish'):
    """
    Genera una tabla de amortización mes a mes
    
    Args:
        monto: Monto del préstamo
        tasa_anual: Tasa de interés anual en porcentaje
        plazo_anios: Plazo en años
        cuota_mensual: Cuota mensual calculada
        lang: Idioma para los nombres de columnas
    
    Returns:
        DataFrame: Tabla de amortización
    """
    # Convertir tasa anual a mensual (en decimal)
    tasa_mensual = (tasa_anual / 100) / 12
    
    # Número total de pagos
    num_pagos = int(plazo_anios * 12)
    
    # Inicializar listas para almacenar los datos
    meses = []
    intereses_pagados = []
    abonos_capital = []
    cuotas_totales = []
    saldos_pendientes = []
    
    # Saldo inicial
    saldo_pendiente = monto
    
    # Calcular mes a mes
    for mes in range(1, num_pagos + 1):
        # Calcular interés del mes
        interes_mes = saldo_pendiente * tasa_mensual
        
        # Calcular abono al capital
        abono_capital = cuota_mensual - interes_mes
        
        # Asegurar que en el último pago se ajuste para que el saldo quede en 0
        if mes == num_pagos:
            abono_capital = saldo_pendiente
            cuota_mensual_ajustada = interes_mes + abono_capital
        else:
            cuota_mensual_ajustada = cuota_mensual
        
        # Actualizar saldo pendiente
        saldo_pendiente = saldo_pendiente - abono_capital
        
        # Asegurar que el saldo no sea negativo (por redondeo)
        if saldo_pendiente < 0.01:
            saldo_pendiente = 0.0
        
        # Agregar a las listas
        meses.append(mes)
        intereses_pagados.append(interes_mes)
        abonos_capital.append(abono_capital)
        cuotas_totales.append(cuota_mensual_ajustada)
        saldos_pendientes.append(saldo_pendiente)
    
    # Obtener nombres de columnas según el idioma
    col_names = translations[lang]
    
    # Crear DataFrame
    tabla = pd.DataFrame({
        col_names['month_col']: meses,
        col_names['interest_paid_col']: intereses_pagados,
        col_names['capital_payment_col']: abonos_capital,
        col_names['total_payment_col']: cuotas_totales,
        col_names['remaining_balance_col']: saldos_pendientes
    })
    
    # Formatear columnas numéricas
    tabla[col_names['interest_paid_col']] = tabla[col_names['interest_paid_col']].round(2)
    tabla[col_names['capital_payment_col']] = tabla[col_names['capital_payment_col']].round(2)
    tabla[col_names['total_payment_col']] = tabla[col_names['total_payment_col']].round(2)
    tabla[col_names['remaining_balance_col']] = tabla[col_names['remaining_balance_col']].round(2)
    
    return tabla

# PÁGINA 1: Calculadora y Resumen
if st.session_state.current_page == 'page1':
    # Campos de entrada
    st.header(t('page1_title'))
    
    col1, col2 = st.columns(2)
    
    with col1:
        monto_prestamo = st.number_input(
            t('loan_amount'),
            min_value=0.0,
            value=100000.0,
            step=1000.0,
            format="%.2f"
        )
    
    with col2:
        tasa_interes_anual = st.number_input(
            t('annual_rate'),
            min_value=0.0,
            value=5.0,
            step=0.1,
            format="%.2f"
        )
    
    plazo_anios = st.number_input(
        t('term_years'),
        min_value=1,
        value=5,
        step=1
    )
    
    st.markdown("---")
    
    # Botón para calcular
    calcular = st.button(t('calculate'), type="primary", use_container_width=True)
    
    # Calcular o actualizar datos cuando se hace clic en el botón
    if calcular:
        if monto_prestamo > 0 and plazo_anios > 0:
            cuota_mensual, total_pagado, intereses_pagados = calcular_credito(
                monto_prestamo, 
                tasa_interes_anual, 
                plazo_anios
            )
            
            # Guardar datos en session_state
            st.session_state.loan_data = {
                'monto': monto_prestamo,
                'tasa': tasa_interes_anual,
                'plazo': plazo_anios,
                'cuota': cuota_mensual,
                'total': total_pagado,
                'intereses': intereses_pagados
            }
        else:
            st.error(t('error_invalid'))
            st.session_state.loan_data = None
    
    # Mostrar resultados si hay datos disponibles
    if st.session_state.loan_data is not None:
        loan_data = st.session_state.loan_data
        
        st.header(t('results'))
        
        # Mostrar resultados en columnas
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                label=t('monthly_payment'),
                value=f"${loan_data['cuota']:,.2f}"
            )
        
        with col2:
            st.metric(
                label=t('total_paid'),
                value=f"${loan_data['total']:,.2f}"
            )
        
        with col3:
            st.metric(
                label=t('interest_paid'),
                value=f"${loan_data['intereses']:,.2f}"
            )
        
        # Información adicional
        st.markdown("---")
        year_word = t('year') if loan_data['plazo'] == 1 else t('years')
        summary_text = t('summary_text').format(
            total=f"{loan_data['total']:,.2f}",
            years=loan_data['plazo'],
            interest=f"{loan_data['intereses']:,.2f}"
        )
        st.info(f"📊 **{t('summary')}:** {summary_text}")
        
        # Botón para ir a la tabla de amortización
        st.markdown("---")
        if st.button(t('view_amortization'), type="primary", use_container_width=True):
            st.session_state.current_page = 'page2'
            st.rerun()

# PÁGINA 2: Tabla de Amortización
elif st.session_state.current_page == 'page2':
    # Verificar que hay datos del préstamo
    if st.session_state.loan_data is None:
        st.warning("⚠️ No hay datos del préstamo. Por favor, regresa a la calculadora." if st.session_state.language == 'Spanish' else "⚠️ No loan data available. Please return to the calculator.")
        if st.button(t('back_to_calculator'), use_container_width=True):
            st.session_state.current_page = 'page1'
            st.rerun()
    else:
        # Botón para volver
        if st.button(t('back_to_calculator'), use_container_width=True):
            st.session_state.current_page = 'page1'
            st.rerun()
        
        st.markdown("---")
        st.header(t('amortization_table'))
        
        # Sección informativa
        with st.expander(f"ℹ️ {t('table_info_title')}", expanded=True):
            st.markdown(t('table_info'))
        
        st.markdown("---")
        st.markdown(f"**{t('table_detail')}**")
        
        # Obtener datos del préstamo
        loan_data = st.session_state.loan_data
        
        # Generar tabla de amortización
        tabla_amortizacion = generar_tabla_amortizacion(
            loan_data['monto'],
            loan_data['tasa'],
            loan_data['plazo'],
            loan_data['cuota'],
            st.session_state.language
        )
        
        # Obtener nombres de columnas para formateo
        col_names = translations[st.session_state.language]
        
        # Formatear la tabla para mostrar valores con formato de moneda
        tabla_display = tabla_amortizacion.copy()
        tabla_display[col_names['interest_paid_col']] = tabla_display[col_names['interest_paid_col']].apply(lambda x: f"${x:,.2f}")
        tabla_display[col_names['capital_payment_col']] = tabla_display[col_names['capital_payment_col']].apply(lambda x: f"${x:,.2f}")
        tabla_display[col_names['total_payment_col']] = tabla_display[col_names['total_payment_col']].apply(lambda x: f"${x:,.2f}")
        tabla_display[col_names['remaining_balance_col']] = tabla_display[col_names['remaining_balance_col']].apply(lambda x: f"${x:,.2f}")
        
        # Mostrar la tabla con estilo
        st.dataframe(
            tabla_display,
            use_container_width=True,
            hide_index=True,
            height=400
        )
        
        # Opción para descargar la tabla
        csv = tabla_amortizacion.to_csv(index=False).encode('utf-8-sig')
        filename_prefix = "tabla_amortizacion" if st.session_state.language == 'Spanish' else "amortization_table"
        st.download_button(
            label=f"📥 {t('download_table')}",
            data=csv,
            file_name=f"{filename_prefix}_{loan_data['monto']}_{loan_data['tasa']}%_{loan_data['plazo']}years.csv",
            mime="text/csv"
        )
