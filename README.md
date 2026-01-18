# Yazarlar Arasi Isbirligi Grafigi (Co-Authorship Network Analyzer)

Bu depo, akademik yayin verilerinden yazarlar arasindaki isbirligi iliskilerini bir graf (network) yapisi olarak modelleyen ve bu ag uzerinde analizler yaparak sonuclari gorsellestiren bir Python projesidir.

This repository contains a Python project that builds a co-authorship network from academic publication data and provides analysis and visualization capabilities over the resulting graph.

## Proje Ozeti (Turkce)

Proje, yazarlar arasindaki ortak yayin bilgilerini kullanarak bir ag olusturur:
- Dugum (node): Yazar
- Kenar (edge): Iki yazarin ayni yayinda birlikte yer almasi

Olusturulan ag uzerinde merkez yazarlar, bagli bilesenler ve yazarlar arasi yollar gibi yapilar incelenir. Ayrica bir arayuz uzerinden yazar ID girerek farkli analiz senaryolari calistirilabilir.

### Gorseller ve Yorum Notlari

1) Tum ag gorunumu (ham ag)
- Bu gorsel, tum yazarlarin ve iliskilerin genel topolojisini gosterir.
- Ag tek parca olmak zorunda degildir; birden fazla bagimsiz alt ag (bagli bilesen) bulunabilir.

![Tum Ag Gorunumu](assets/network_full.png)

2) Bagli bilesenler ve star/topoloji desenleri
- Bu gorselde, ayri bagli bilesenlerin ve sik gorulen star benzeri yapilarin (merkezde bir yazar ve etrafinda baglantilar) daha belirgin oldugu gorulur.
- Merkez dugumlerin daha yogun baglantiya sahip olmasi, akademik aglarda sik rastlanan "hub yazar" desenini yansitir.

![Bagli Bilesenler](assets/components.png)

3) Interaktif arayuz ve kontrol paneli
- Bu ekranda, yazar ID girerek farkli analiz senaryolari calistirilabilir.
- Sag taraftaki kontrol paneli uzerinden iki yazar arasi analiz, yazar silme ve en uzun yol gibi islemler tetiklenir.

![Arayuz ve Kontrol Paneli](assets/graph_ui_with_controls.png)

## Isterler (Analiz Senaryolari) - Turkce

Arayuzde yer alan "Ister" butonlari, graf uzerinde farkli senaryolari calistirmak icin tasarlanmistir. Projede 1'den 7'ye kadar olan isterler, yazar ID girisleri ile birlikte ag uzerinde belirli analizleri tetikler.

Not: Isterlerin isimleri ve ayrintilari, proje uygulamasindaki implementasyona gore degisebilir. Asagidaki maddeler arayuzde gorunen input alanlariyla uyumlu sekilde aciklanmistir.

1. Ister
- Yazarlar arasi isbirligi grafiginin olusturulmasi ve temel gorsellestirme.

2. Ister
- Girilen iki yazar ID uzerinden iliski/komsuluk veya baglantinin incelenmesi (dogrudan veya dolayli).

3. Ister
- Belirtilen yazar ID'nin agdan kaldirilmasi (dugum ve ilgili kenarlarin silinmesi).

4. Ister
- Agin bagli bilesenlerinin incelenmesi (ag kac parcaya ayriliyor, hangi alt aglar var).

5. Ister
- En yuksek baglanti sayisina (degree) sahip yazar(lar)in tespit edilmesi.

6. Ister
- Belirli bir yazarin alt aginin (ego network) veya komsuluk yapisinin gosterilmesi.

7. Ister
- "En uzun yol" senaryosu icin girilen yazar ID uzerinden agin yayiliminin incelenmesi (graf capina yaklasan bir analiz).

## Kurulum ve Calistirma (Turkce)

1) Sanal ortam (opsiyonel ama onerilir)
- Python surumu: Projede kullanilan ortama gore degisebilir (ornek: Python 3.9)

2) Calistirma
- Proje tek dosya yapisinda ise:
  python yazar_projesi.py

Not: Eger ek kutuphaneler gerekiyorsa requirements.txt olusturup kurulum adimini eklemek gerekir.

## Project Summary (English)

The project builds a co-authorship network from publication data:
- Node: Author
- Edge: A relationship between two authors who appear in the same publication

The resulting network can be analyzed to explore central authors, connected components, and author-to-author relationships. The UI provides inputs for author IDs and triggers different analysis scenarios through the "Ister" buttons.

### Visuals and Notes

1) Full network overview
- Shows the overall topology of the network.
- The network may contain multiple connected components rather than a single giant component.

![Full Network Overview](assets/network_full.png)

2) Connected components and star-like patterns
- Makes structural patterns more apparent, including star-like subgraphs where one central author connects to many others.
- Such patterns are common in academic collaboration networks.

![Connected Components](assets/components.png)

3) Interactive UI and control panel
- Allows users to enter author IDs and run different scenarios.
- The right-side panel triggers analysis operations such as author-to-author queries, removing an author node, and a longest-path style scenario.

![UI and Control Panel](assets/graph_ui_with_controls.png)

## Scenarios (Ister Buttons) - English

The "Ister" buttons are designed to trigger different graph analysis scenarios using the provided author ID inputs. Depending on the implementation, each button runs a specific operation over the graph.

1. Ister
- Build and visualize the co-authorship graph.

2. Ister
- Analyze the relationship between two author IDs (direct or indirect connectivity).

3. Ister
- Remove an author node from the graph (delete the node and its edges).

4. Ister
- Analyze connected components (how the graph is partitioned into subgraphs).

5. Ister
- Identify the author(s) with the highest degree (most collaborations).

6. Ister
- Show a selected author's local subgraph (ego network / neighborhood).

7. Ister
- Run a longest-path style scenario starting from a given author ID to inspect the network's spread.

## Run Instructions (English)

- If the project is a single-file script:
  python yazar_projesi.py

If external dependencies are required, add a requirements.txt and install with:
  pip install -r requirements.txt

## Repository Notes

- assets/ contains the images used in this README.
- IDE and cache directories (such as .vs and __pycache__) are intentionally ignored via .gitignore.
