(function (root) {
  "use strict";

  const UNITS = [
    "zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove",
    "dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete",
    "dezoito", "dezenove"
  ];
  const TENS = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"];
  const HUNDREDS = ["", "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos", "seiscentos", "setecentos", "oitocentos", "novecentos"];

  function underThousand(value) {
    const n = Math.floor(value);
    if (n < 20) return UNITS[n];
    if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? " e " + UNITS[n % 10] : "");
    if (n === 100) return "cem";
    return HUNDREDS[Math.floor(n / 100)] + (n % 100 ? " e " + underThousand(n % 100) : "");
  }

  function integerToWords(value) {
    const n = Math.floor(Number(value));
    if (!Number.isSafeInteger(n) || n < 0) return String(value);
    if (n < 1000) return underThousand(n);

    if (n < 1000000) {
      const thousands = Math.floor(n / 1000);
      const remainder = n % 1000;
      const prefix = thousands === 1 ? "mil" : underThousand(thousands) + " mil";
      if (!remainder) return prefix;
      return prefix + (remainder < 100 || remainder % 100 === 0 ? " e " : ", ") + underThousand(remainder);
    }

    if (n < 1000000000) {
      const millions = Math.floor(n / 1000000);
      const remainder = n % 1000000;
      const prefix = millions === 1 ? "um milhão" : integerToWords(millions) + " milhões";
      if (!remainder) return prefix;
      return prefix + (remainder < 100 || remainder % 100 === 0 ? " e " : ", ") + integerToWords(remainder);
    }

    return n.toLocaleString("pt-BR");
  }

  function decimalToWords(rawValue) {
    const normalized = String(rawValue).replace(",", ".");
    const parts = normalized.split(".");
    const whole = integerToWords(Number(parts[0] || 0));
    if (parts[1] && Number(parts[1])) {
      return whole + " vírgula " + integerToWords(Number(parts[1]));
    }
    return whole;
  }

  function currencyToWords(_match, sign, integerPart, centsPart) {
    const whole = Number(integerPart.replace(/\./g, ""));
    const cents = Number((centsPart || "0").padEnd(2, "0"));
    let result = (sign ? "menos " : "") + integerToWords(whole) + (whole === 1 ? " real" : " reais");
    if (cents) result += " e " + integerToWords(cents) + (cents === 1 ? " centavo" : " centavos");
    return result;
  }

  function normalizeSpeechText(input) {
    return String(input == null ? "" : input)
      .normalize("NFC")
      .replace(/R\$\s*(-?)\s*(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d{1,2}))?/gi, currencyToWords)
      .replace(/([+-]?)\s*(\d+(?:[.,]\d+)?)\s*(?:p\.?\s*p\.?|pontos?\s+percentuais?)/gi, function (_match, sign, number) {
        const prefix = sign === "+" ? "mais " : sign === "-" ? "menos " : "";
        return prefix + decimalToWords(number) + " pontos percentuais";
      })
      .replace(/([+-]?)\s*(\d+(?:[.,]\d+)?)\s*%/g, function (_match, sign, number) {
        const prefix = sign === "+" ? "mais " : sign === "-" ? "menos " : "";
        return prefix + decimalToWords(number) + " por cento";
      })
      .replace(/\b(agente|assistente|sou|me chamo|chamo-me|converse com|fale com|falar com|o nome é|nome do agente é|nome|pelo nome|com o|do|ao|para o)\s+X\b/gi, "$1 Équis")
      .replace(/(^|[.!?]\s*)X(?=\s|[,.!?])/gi, "$1Équis");
  }

  const api = { normalizeSpeechText, integerToWords, decimalToWords };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (root) root.ExperianSpeechText = api;
})(typeof window !== "undefined" ? window : globalThis);
