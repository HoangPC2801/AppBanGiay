package com.example.appbangiay.ui

fun formatTien(value: Float): String {
    return "%,.0f".format(value).replace(",", ".")
}
