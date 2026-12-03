package dev.boduarelabs.prestiti

import android.app.Activity
import android.os.Bundle
import android.widget.*
import org.json.JSONArray
import org.json.JSONObject
import java.io.File

class MainActivity : Activity() {
    private lateinit var file: File
    private lateinit var adapter: ArrayAdapter<String>
    private val rows = mutableListOf<String>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        file = File(filesDir, "prestiti.json")
        val layout = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        val cosaInput = EditText(this).apply { hint = "Cosa" }
        val chiInput = EditText(this).apply { hint = "A chi" }
        val entroInput = EditText(this).apply { hint = "Entro AAAA-MM-GG" }
        val addBtn = Button(this).apply { text = "Presta" }
        val list = ListView(this)
        adapter = ArrayAdapter(this, android.R.layout.simple_list_item_1, rows)
        list.adapter = adapter
        addBtn.setOnClickListener {
            val c = cosaInput.text.toString()
            val a = chiInput.text.toString()
            if (c.isNotBlank() && a.isNotBlank()) {
                appendLoan(c, a, entroInput.text.toString())
                cosaInput.text.clear(); chiInput.text.clear(); entroInput.text.clear()
            }
        }
        list.setOnItemLongClickListener { _, _, pos, _ ->
            markBack(pos); true
        }
        layout.addView(cosaInput); layout.addView(chiInput)
        layout.addView(entroInput); layout.addView(addBtn); layout.addView(list)
        setContentView(layout)
        refresh()
    }

    private fun readAll(): JSONArray {
        if (!file.exists()) return JSONArray()
        return try { JSONArray(file.readText()) } catch (e: Exception) { JSONArray() }
    }

    private fun refresh() {
        rows.clear()
        val a = readAll()
        for (i in 0 until a.length()) {
            val o = a.getJSONObject(i)
            val done = o.optBoolean("restituito")
            rows.add((if (done) "✓ " else "") + "${o.optString("cosa")} → ${o.optString("aChi")} · entro ${o.optString("entro", "-")}")
        }
        adapter.notifyDataSetChanged()
    }

    private fun appendLoan(c: String, a: String, e: String) {
        val all = readAll()
        all.put(JSONObject().put("cosa", c).put("aChi", a).put("entro", e).put("restituito", false))
        file.writeText(all.toString())
        refresh()
        Toast.makeText(this, "Segnato (tieni premuto per 'restituito')", Toast.LENGTH_SHORT).show()
    }

    private fun markBack(pos: Int) {
        val all = readAll()
        if (pos < all.length()) {
            all.getJSONObject(pos).put("restituito", true)
            file.writeText(all.toString())
            refresh()
        }
    }
}
