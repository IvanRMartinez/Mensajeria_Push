package com.example.mensajeriapushs

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.example.mensajeriapushs.ui.theme.MensajeriaPushsTheme
import com.google.firebase.messaging.FirebaseMessaging




class MainActivity : ComponentActivity() {


    private val tokenText = mutableStateOf("Cargando token...")

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()

        // 2. Llamamos a Firebase para obtener el token
        FirebaseMessaging.getInstance().token.addOnCompleteListener { task ->
            if (task.isSuccessful) {
                val tokenGenerado = task.result
                tokenText.value = tokenGenerado ?: "Token vacío"
                // También lo mandamos al Logcat por si acaso
                Log.d("FCM_ITSUR", "TOKEN: $tokenGenerado")
            } else {
                tokenText.value = "Error: ${task.exception?.message}"
                Log.e("FCM_ITSUR", "Error al obtener token", task.exception)
            }
        }

        setContent {
            MensajeriaPushsTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    // 3. Mostramos el estado en la interfaz
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(innerPadding)
                            .padding(16.dp),
                    ) {
                        Text(
                            text = "Tu Token de Firebase es:",
                            modifier = Modifier.padding(bottom = 8.dp)
                        )
                        SelectionContainer {
                            // Al cambiar 'tokenText.value', Compose redibuja este texto automáticamente
                            Text(text = tokenText.value)
                        }
                    }
                }
            }
        }
    }
}