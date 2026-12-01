// =============================================================
// ARCHIVO:   recuperar_validaciones.js
// FUNCION:   Validaciones del lado del cliente para las 3 etapas
//            del Caso de Uso Recuperar contrasena — CU-003
// PROYECTO:  PMV Plataforma Legal - SENA ADSO
// =============================================================

document.addEventListener('DOMContentLoaded', function () {

    // ---------------------------------------------------------
    // 1. ETAPA 1: Formulario "Recuperar contrasena" (RF03 / RNF01 / RNF03)
    // ---------------------------------------------------------
    const formCorreo = document.getElementById('formulario-recuperar-correo');

    if (formCorreo) {
        const inputCorreo = document.getElementById('correo_electronico');

        // RNF01: Situar el foco inicial en el campo de correo
        if (inputCorreo) {
            inputCorreo.focus();

            // RNF03: Retroalimentacion inmediata en tiempo real al escribir
            inputCorreo.addEventListener('input', function () {
                limpiarErrores();
            });
        }

        formCorreo.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const valor = inputCorreo ? inputCorreo.value.trim() : '';
            const patronCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

            // Paso 5.1 - 5.3 (RF03): Si esta vacio o tiene formato invalido -> "Ingresa un correo valido"
            if (valor === '' || !patronCorreo.test(valor)) {
                mostrarError('correo_electronico', 'Ingresa un correo válido');
                if (inputCorreo) inputCorreo.focus();
                return;
            }

            formCorreo.submit();
        });
    }

    // ---------------------------------------------------------
    // 2. ETAPA 2: Formulario "Verificar codigo" (RF10 / RNF10)
    // ---------------------------------------------------------
    const formCodigo = document.getElementById('formulario-verificar-codigo');

    if (formCodigo) {
        const inputCodigo = document.getElementById('codigo');

        if (inputCodigo) {
            inputCodigo.focus();
            inputCodigo.addEventListener('input', function () {
                limpiarErrores();
            });
        }

        formCodigo.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const valorCodigo = inputCodigo ? inputCodigo.value.trim() : '';
            const patronSeisDigitos = /^\d{6}$/;

            // Paso 14.1 - 14.3 (RF10): Exactamente 6 digitos numericos (no cuenta como intento fallido)
            if (!patronSeisDigitos.test(valorCodigo)) {
                mostrarError('codigo', 'Ingresa el código de 6 dígitos');
                if (inputCodigo) inputCodigo.focus();
                return;
            }

            formCodigo.submit();
        });
    }

    // ---------------------------------------------------------
    // 3. ETAPA 3: Formulario "Nueva contrasena" (RF15, RF16 / RNF15)
    // ---------------------------------------------------------
    const formNueva = document.getElementById('formulario-nueva-contrasena');

    if (formNueva) {
        const inputNueva = document.getElementById('nueva_contrasena');
        const inputConfirmar = document.getElementById('confirmar_contrasena');

        if (inputNueva) {
            inputNueva.focus();
        }

        formNueva.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const claveNueva = inputNueva ? inputNueva.value : '';
            const claveConfirmar = inputConfirmar ? inputConfirmar.value : '';

            // Paso 24.1 - 24.3 (RF15 / RNF15): Verificar que sean identicas; si no, mostrar error y limpiar ambos campos
            if (claveNueva !== claveConfirmar) {
                mostrarError('confirmar_contrasena', 'Las contraseñas no coinciden');
                if (inputNueva) inputNueva.value = '';
                if (inputConfirmar) inputConfirmar.value = '';
                if (inputNueva) inputNueva.focus();
                return;
            }

            // Paso 25.1 - 25.3 (RF16 / RNF15): Verificar minimo 8 caracteres; si no, mostrar error y limpiar ambos campos
            if (claveNueva.length < 8) {
                mostrarError('nueva_contrasena', 'La contraseña debe tener mínimo 8 caracteres');
                if (inputNueva) inputNueva.value = '';
                if (inputConfirmar) inputConfirmar.value = '';
                if (inputNueva) inputNueva.focus();
                return;
            }

            formNueva.submit();
        });
    }

    // ---------------------------------------------------------
    // FUNCIONES AUXILIARES (Mismo patron de ingreso_validaciones.js)
    // ---------------------------------------------------------
    function mostrarError(id, mensaje) {
        const span = document.getElementById('error-' + id);
        const input = document.getElementById(id);

        if (span) {
            span.textContent = mensaje;
            span.style.display = 'block';
        }

        if (input) {
            input.classList.add('input-error');
        }
    }

    function limpiarErrores() {
        document.querySelectorAll('.error-campo').forEach(s => {
            s.textContent = '';
            s.style.display = 'none';
        });

        document.querySelectorAll('.input-campo').forEach(i => {
            i.classList.remove('input-error');
        });
    }

});
