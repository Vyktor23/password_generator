# 🔐 Generador de Password Seguras

Generador de consola en Python para crear **contraseñas robustas y personalizadas**, tanto para uso personal como corporativo.  
Incluye mayúsculas, minúsculas, números, símbolos y la opción de usar palabra o número específico.  
Además, guarda un historial de las contraseñas generadas y evita contraseñas comunes o duplicadas con las anteriores generadas.

--------------------------------------------------------------------------------------------------

## 🚀 ¿Cómo usar?

```bash
1. Clona el repositorio.

2. Instala dependencias.

3. Ejecuta el generador: 

python password_generator.py

```

--------------------------------------------------------------------------------------------------

## 🎯 Características principales

- Genera contraseñas seguras siguiendo estándares NIST y buenas prácticas internacionales.

- Personalización completa de caracteres.

- Evita usar contraseñas comunes con el archivo common_passwords.txt.

- Compatible con contraseñas de hasta 512 caracteres.

- Interfaz intuitiva en terminal usando colorama.

- Mantiene un historial de contraseñas generadas en passwords.json evitando duplicación.

- La contraseña generada se copia automáticamente al portapapeles.

--------------------------------------------------------------------------------------------------

## 🔧 Parámetros del generador

```bash
| Parámetro         | Descripción                                                              |
| ----------------- | ------------------------------------------------------------------------ |
| **Longitud**      | Número total de caracteres de la contraseña (mínimo 8 – máximo 512).     |
| **Mayúsculas**    | Incluir letras A-Z.                                                      |
| **Minúsculas**    | Incluir letras a-z.                                                      |
| **Números**       | Incluir dígitos 0-9.                                                     |
| **Símbolos**      | Incluir caracteres especiales: `!@#$%^&*()_+-=[]{};:',.<>?/              |
| **Palabra/Número**| Opcional: palabra o número que se mezclará con los caracteres aleatorios.|
```


--------------------------------------------------------------------------------------------------

## 📂 Estructura del proyecto

```bash
password-generator/
├─ password_generator.py      # Código principal del generador
├─ passwords.json             # Historial de contraseñas generadas
├─ common_passwords.txt       # Lista de principales contraseñas comunes
└─ README.md
```

--------------------------------------------------------------------------------------------------

## 🤝 Contribuciones

Tu ayuda hace crecer este proyecto 🔼

¿Tienes una idea para mejorar el generador, optimizar el código o agregar nuevas funciones?   

Sigue estos pasos para colaborar:

```bash
1. Realiza un fork del repositorio:

   https://github.com/usuario/password-generator/fork

2. Crea una nueva rama para tu mejora:

   git checkout -b feature/nueva-funcionalidad

3. Realiza tus cambios y haz commit con un mensaje claro:

   git commit -m "Agrega nueva funcionalidad para XYZ"

4. Envía tus cambios a tu fork:

   git push origin feature/nueva-funcionalidad

5. Abre un Pull Request describiendo los cambios realizados.
```

💡 **Sugerencia:** Antes de enviar tu PR (Pull Request), asegúrate de probar tu código en local.
Si tu contribución mejora la experiencia del usuario o la seguridad, ¡tendrá prioridad! 

Gracias por ayudar a mantener este generador útil, seguro y actualizado 🙌

--------------------------------------------------------------------------------------------------

## 📜 Licencia


Este proyecto está publicado bajo la **Licencia MIT**.  

Esto significa que puedes:  
✅ **Usar** este código para tus propios proyectos (personales o comerciales).  
✅ **Modificarlo** y adaptarlo a tus necesidades.  
✅ **Compartirlo o distribuirlo** libremente.  

Solo se pide lo siguiente:  
- Mantener el **aviso de derechos de autor** original en cualquier copia del proyecto.  
- No ofrecer garantías sobre el software.  


Consulta el texto completo de la licencia [aquí](LICENSE).

