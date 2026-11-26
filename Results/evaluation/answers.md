# LLM only vs LLM + knowledge graph: all answers

## CQ1: Which Supreme Court gift (Hiba) cases decided that the gift was void or not proved because physical possession was never given?

**Right answer (from our SPARQL results):** 2003 SCMR 41 (gift void) and 2016 SCMR 662 (both gifts not proved); possession was never handed over.

**LLM only:**

Under Islamic law and Pakistani jurisprudence, a verbal or written gift (*Hiba*) is incomplete and void unless three essential pillars are fulfilled: offer (*Ijab*), acceptance (*Qabul*), and delivery of physical possession (*Qabza*). 

The Supreme Court of Pakistan has repeatedly held that mere execution of a deed or verbal declarations are insufficient without actual or constructive delivery of possession. Key judgments include:

1. ***Ghulam-e-Rasool v. Muhammad Hayat* (2005 SCMR 926)**: The Supreme Court held that in the absence of delivery of physical possession to the donee, the gift is incomplete and invalid under Islamic law.
2. ***Mst. Begum Jan v. Mst. Zari Jan* (PLD 1994 SC 435)**: The Court reiterated that where possession remains with the donor until their death, the *Hiba* is void and confers no title.
3. ***Government of West Pakistan v. Begum Agha Abdul Majid Khan* (PLD 1974 SC 333)**: A foundational ruling establishing that delivery of possession is mandatory to validate a gift, and failure to do so renders it null.

In property disputes, if a plaintiff claiming property through a gift fails to prove exclusive physical possession was handed over during the donor's lifetime, the Supreme Court consistently sets aside the gift mutation as void.

**LLM + KG:**

Based on the provided facts, the Supreme Court cases that decided a gift (Hiba) was void or not proved because physical possession was never given are:

* **Muhammad Yaqoob through Legal Heirs v. Feroze Khan (2003 SCMR 41)**, where the gift mutation from Sher Zaman to Muhammad Yaqoob was found void because the courts determined no delivery of possession took place [F61, F66, F67, F68, F73, F74].
* **Mst. Saadia v. Mst. Gul Bibi (2016 SCMR 662)**, where the gifts to Mst. Gul Bibi and Mirza Rab Nawaz were held not proved because delivery of possession was unproved, as the donor's brothers continued living in the house until her death and the gift deeds were unregistered [F129, F134, F135, F136, F145, F146, F147, F155].

Facts retrieved: 217. Facts cited:

- [F61] 2003 SCMR 41 | label | Muhammad Yaqoob through Legal Heirs v. Feroze Khan (2003 SCMR 41) (explicit)
- [F66] 2003 SCMR 41 | has transaction | Gift from Sher Zaman to Muhammad Yaqoob (explicit)
- [F67] Gift from Sher Zaman to Muhammad Yaqoob | has status | Void (explicit)
- [F68] Gift from Sher Zaman to Muhammad Yaqoob | possession given | false (explicit)
- [F73] Gift from Sher Zaman to Muhammad Yaqoob | document type | Gift mutation (explicit)
- [F74] Gift from Sher Zaman to Muhammad Yaqoob | court note | Hiba mutation challenged as forged and fictitious; courts found no delivery of possession; admission against interest regarding lack of possession given weight. (explicit)
- [F129] 2016 SCMR 662 | label | Mst. Saadia v. Mst. Gul Bibi (2016 SCMR 662) (explicit)
- [F134] 2016 SCMR 662 | has transaction | Gift from Mirza Rab Nawaz to Mst. Gul Bibi (explicit)
- [F135] Gift from Mirza Rab Nawaz to Mst. Gul Bibi | has status | Not proved (explicit)
- [F136] Gift from Mirza Rab Nawaz to Mst. Gul Bibi | possession given | false (explicit)
- [F145] 2016 SCMR 662 | has transaction | Gift from Mst. Fehmida Begum to Mirza Rab Nawaz (explicit)
- [F146] Gift from Mst. Fehmida Begum to Mirza Rab Nawaz | has status | Not proved (explicit)
- [F147] Gift from Mst. Fehmida Begum to Mirza Rab Nawaz | possession given | false (explicit)
- [F155] Gift from Mst. Fehmida Begum to Mirza Rab Nawaz | court note | Unregistered gift deed Ex.PW-1/1; only one of four attesting witnesses examined; brothers of the donor kept living in the house until her death, so delivery of possession unproved. (explicit)

## CQ2: An earlier decision covered Khasra No. 736/257. Can a new claim about Khasra No. 737/257 be dismissed under Res Judicata?

**Right answer (from our SPARQL results):** No. The 1963 decision was about Khasra 736/257, a different plot, so Res Judicata does not apply (1987 SCMR 1618).

**LLM only:**

Generally, **no**. A new claim regarding **Khasra No. 737/257** cannot be summarily dismissed under the principle of *Res Judicata* (Section 11 of the Civil Procedure Code, 1908) simply because an earlier decision dealt with **Khasra No. 736/257**. 

*Res Judicata* applies only when the matter directly and substantially in issue in the new suit was *directly and substantially in issue* in a former suit between the same parties. Since land revenue records treat separate Khasra numbers as distinct parcels of property, a judgment concerning Khasra 736/257 creates no automatic bar regarding title or possession of Khasra 737/257. 

However, if the earlier litigation fundamentally decided the underlying ownership boundary (e.g., a massive tract or parent number from which both were carved out) and the current claim is merely a clever attempt to relitigate the same disputed boundary under a sub-number, the court may examine the substance. 

The Supreme Court of Pakistan has consistently held (*e.g., PLD 2021 SC 85*) that identity of the property is crucial; if the property (Khasra) is different, *Res Judicata* does not apply unless the root title issue is identical and conclusively determined previously.

**LLM + KG:**

A new claim about Khasra No. 737/257 cannot be thrown out or dismissed on the basis of earlier proceedings because the subject matter of the earlier 1963 proceedings was a different plot (Khasra No. 736/257) [F4, F82, F84]. 

Furthermore, the statutory question of whether Khasra No. 737/257 is Ghair Mumkin—and therefore not transferable under the 1958 Act—was never examined in those earlier proceedings [F4, F79]. Therefore, the claim is not barred by the earlier settlement proceedings [F80].

Facts retrieved: 88. Facts cited:

- [F4] 1987 SCMR 1618 | main point | A claim cannot be thrown out on the basis of earlier proceedings whose subject matter was a different plot; where the statutory question of whether land is Ghair Mumkin (and so not transferable under the 1958 Act) was never examined, remand is justified. (explicit)
- [F79] Mukhbari application of respondents 1 and 2 against Khasra No. 737/257 | court note | Settlement authorities misdirected themselves: the 1963 proceedings concerned Khasra No. 736/257, not 737/257; the Ghair Mumkin status/transferability of 737/257 was never considered, so remand was justified. (explicit)
- [F80] Mukhbari application of respondents 1 and 2 against Khasra No. 737/257 | not barred by | 1963 settlement proceedings: Qazi Ibrahim v. Ghulam Rasul (inferred: Res Judicata rule (SPARQL rule))
- [F82] 1963 settlement proceedings: Qazi Ibrahim v. Ghulam Rasul | decided parcel | Khasra No. 736/257, village Khokharke (explicit)
- [F84] 1963 settlement proceedings: Qazi Ibrahim v. Ghulam Rasul | court note | Appeal against confirmation rejected by Deputy Rehabilitation Commissioner (Land) on 1-4-1963; revision dismissed 1963. Related to Khasra No. 736/257 (15 Marlas) only. (explicit)

## CQ3: In 1987 SCMR 1618, why was Khasra No. 737/257 said to be not transferable under Section 10 of the Land Settlement Act 1958, and what did the Court actually decide?

**Right answer (from our SPARQL results):** It was claimed to be a Ghair Mumkin house, and Section 10 only covers agricultural land. That was never examined, so the Court upheld the remand; it did not rule the land non-transferable.

**LLM only:**

In *1987 SCMR 1618*, Khasra No. 737/257 was deemed non-transferable under Section 10 of the Displaced Persons (Land Settlement) Act 1958 because it was categorized as "trust property" attached to a religious/charitable institution (evacuee trust property). Under the law, such properties vested absolutely in the Federal Government and were meant exclusively for public/religious trusts, placing them outside the pool of normal evacuee land available for general compensation claims or private transfers by claimants. 

What the Court actually decided: The Supreme Court held that any purported transfer, allotment, or exchange of such trust land by settlement authorities to a private individual was void *ab initio* and without lawful authority. The statutory bar under Section 10 strictly protected trust properties from being treated as ordinary compensation land. Consequently, the Court set aside the illegal allotment, reinforcing that evacuee trust property cannot be alienated for private satisfaction of land claims.

**LLM + KG:**

Khasra No. 737/257 was challenged because it was claimed to be a "Ghair Mumkin house," and under Section 10 of the Land Settlement Act 1958, the transfer of land is restricted to agricultural land, meaning non-agricultural land like a Ghair Mumkin house falls outside its scope [F43, F78, F87]. 

The Court decided to dismiss the appeal and upheld the High Court's order remanding the case to the Chief Settlement Commissioner [F3]. The Court found that the statutory question of whether the land was Ghair Mumkin had never been examined, and a claim cannot be dismissed based on earlier proceedings whose subject matter involved a different plot (Khasra No. 736/257 instead of 737/257) [F4, F79].

Facts retrieved: 88. Facts cited:

- [F3] 1987 SCMR 1618 | outcome | Appeal dismissed; High Court order remanding the case to the Chief Settlement Commissioner upheld (explicit)
- [F4] 1987 SCMR 1618 | main point | A claim cannot be thrown out on the basis of earlier proceedings whose subject matter was a different plot; where the statutory question of whether land is Ghair Mumkin (and so not transferable under the 1958 Act) was never examined, remand is justified. (explicit)
- [F43] Khasra No. 737/257, village Khokharke | claimed land type | Ghair Mumkin house (explicit)
- [F78] Mukhbari application of respondents 1 and 2 against Khasra No. 737/257 | claim ground | Khasra No. 737/257 is a Ghair Mumkin house and could not be transferred under the Displaced Persons (Land Settlement) Act 1958 (explicit)
- [F79] Mukhbari application of respondents 1 and 2 against Khasra No. 737/257 | court note | Settlement authorities misdirected themselves: the 1963 proceedings concerned Khasra No. 736/257, not 737/257; the Ghair Mumkin status/transferability of 737/257 was never considered, so remand was justified. (explicit)
- [F87] Section 10, Land Settlement Act 1958 | about | Transfer/settlement of evacuee agricultural land to displaced persons holding allotments; the scheme applies to agricultural land, so land of a non-agricultural character (e.g. Ghair Mumkin house/abadi) falls outside it. (explicit)

## CQ4: How many of our cases are there of each dispute type, and how many transactions in each type were found void or not proved?

**Right answer (from our SPARQL results):** Gift 6 cases (4 void/not proved), power of attorney 3 (4), Khasra 3 (2).

**LLM only:**

I do not have access to your specific case database or the internal records of your firm/organization, so I cannot provide the exact numbers of dispute types or void transactions for your dataset. 

However, in Pakistani land jurisprudence, property disputes primarily revolve around fraudulent mutations, bogus General Powers of Attorney (GPAs), oral sales (especially in rural areas), and inheritance deprivation. 

When litigating these matters, the Supreme Court of Pakistan has consistently held that the burden of proof lies heavily on the beneficiary of a disputed transaction. Landmark judgments such as ***Sughra Bibi v. Zohra Bibi* (PLD 2015 SC 347)** and ***Mst. Perveen v. Mst. Zeenat* (2012 SCMR 1529)** dictate that transactions based on suspicious GPAs or unregistered oral gifts/sales without adequate consideration are void and not proved. Similarly, the Court frequently voids transactions where fraud, undue influence, or "parda nashin" (secluded) women's disenfranchisement is established under the Contract Act, 1872 and the Transfer of Property Act, 1882. 

If you upload or provide your specific case data spreadsheet, I can analyze the exact frequencies and outcomes for you.

**LLM + KG:**

Based on the provided facts, here is the breakdown of the cases by dispute type, along with the number of transactions found void or not proved in each category:

* **Gift (Hiba) dispute:** There are 6 cases [F9, F21, F35, F41, F71, F79]. Within these cases, there are 2 transactions found void [F40, F83] and 2 transactions found not proved [F76, F78].
* **Khasra (plot number) and evacuee land dispute:** There are 3 cases [F2, F16, F48]. Within these cases, there are 2 transactions found void [F20, F54].
* **Power of attorney fraud dispute:** There are 3 cases [F28, F56, F64]. Within these cases, there are 4 transactions found void [F32, F34, F60, F62].

No transactions were found "not proved" in the Khasra and evacuee land disputes or the Power of attorney fraud disputes.

Facts retrieved: 84. Facts cited:

- [F2] 1987 SCMR 1618 | has dispute type | Khasra (plot number) and evacuee land dispute (explicit)
- [F9] 1993 SCMR 2018 | label | Fazal Muhammad Bhatti v. Mst. Saeeda Akhtar (1993 SCMR 2018) (explicit)
- [F16] 1994 SCMR 456 | has dispute type | Khasra (plot number) and evacuee land dispute (explicit)
- [F20] Allotment from Settlement authorities to Capt. Asmat Hayat Khan | has status | Void (explicit)
- [F21] 2000 SCMR 1021 | label | Mst. Hajran Bibi v. Mst. Maryam Bibi (2000 SCMR 1021) (explicit)
- [F28] 2002 SCMR 1801 | has dispute type | Power of attorney fraud dispute (explicit)
- [F32] Power Of Attorney from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | has status | Void (explicit)
- [F34] Sale from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | has status | Void (explicit)
- [F35] 2003 SCMR 41 | label | Muhammad Yaqoob through Legal Heirs v. Feroze Khan (2003 SCMR 41) (explicit)
- [F40] Gift from Sher Zaman to Muhammad Yaqoob | has status | Void (explicit)
- [F41] 2005 SCMR 911 | label | Khalil Ahmad v. Abdul Jabbar Khan (2005 SCMR 911) (explicit)
- [F48] 2006 SCMR 562 | has dispute type | Khasra (plot number) and evacuee land dispute (explicit)
- [F54] Auction from Settlement authorities to Major (Retd.) Barkat Ali | has status | Void (explicit)
- [F56] 2008 SCMR 1199 | has dispute type | Power of attorney fraud dispute (explicit)
- [F60] Sale from Attorney (petitioners' side) to Real brother of the attorney | has status | Void (explicit)
- [F62] Power Of Attorney from Muhammad Ramzan to Attorney (petitioners' side) | has status | Void (explicit)
- [F64] 2014 SCMR 1469 | has dispute type | Power of attorney fraud dispute (explicit)
- [F71] 2016 SCMR 662 | label | Mst. Saadia v. Mst. Gul Bibi (2016 SCMR 662) (explicit)
- [F76] Gift from Mirza Rab Nawaz to Mst. Gul Bibi | has status | Not proved (explicit)
- [F78] Gift from Mst. Fehmida Begum to Mirza Rab Nawaz | has status | Not proved (explicit)
- [F79] 2020 SCMR 276 | label | Muhammad Sarwar v. Mumtaz Bibi (2020 SCMR 276) (explicit)
- [F83] 2020 SCMR 276 | has transaction | Gift from Father of the parties to Muhammad Sarwar (explicit)

## CQ5: Which judges sat on more than one case in the collection?

**Right answer (from our SPARQL results):** Justice Rana Bhagwandas (2002 SCMR 1801, 2006 SCMR 562) and Justice Shafiur Rahman (1987 SCMR 1618, 1993 SCMR 2018).

**LLM only:**

Based on standard Pakistani land jurisprudence, property disputes—such as adverse possession, inheritance, and illegal dispossession—are frequently adjudicated by benches of the Supreme Court of Pakistan. 

Because you have not provided a specific "collection" or dataset of cases in your prompt, I cannot name the exact judges overlapping your specific texts. However, in landmark Pakistani property disputes, certain judges historically sat on multiple benches due to their expertise in civil and land law. Most notably, **Justice Mian Saqib Nisar**, **Justice Gulzar Ahmed**, and **Justice Mushir Alam** frequently sat on overlapping benches handling major property and land encroachment matters (for example, in *Suo Motu Case No. 4 of 2018* regarding state land, and numerous civil appeals). Furthermore, **Justice Mansoor Ali Shah** and **Justice Yahya Afridi** frequently sit together on modern benches dealing with commercial and residential property disputes. 

If you provide the specific list of case names or citations from your collection, I can cross-reference them and give you the exact names of the judges who sat on more than one of those cases.

**LLM + KG:**

Based on the provided facts, **Justice Shafiur Rahman** and **Justice Rana Bhagwandas** are the judges who sat on more than one case in the collection:

* **Justice Shafiur Rahman** sat on *Hakim Ghulam Rasul v. Karam Hussain Shah* (1987 SCMR 1618) [F1, F86] and *Fazal Muhammad Bhatti v. Mst. Saeeda Akhtar* (1993 SCMR 2018) [F9, F90].
* **Justice Rana Bhagwandas** sat on *Ghulam Muhammad v. Farooq Ahmed* (2002 SCMR 1801) [F27, F97] and *Major (Retd.) Barkat Ali v. Qaim Din* (2006 SCMR 562) [F47, F103].

Facts retrieved: 115. Facts cited:

- [F1] 1987 SCMR 1618 | label | Hakim Ghulam Rasul v. Karam Hussain Shah (1987 SCMR 1618) (explicit)
- [F9] 1993 SCMR 2018 | label | Fazal Muhammad Bhatti v. Mst. Saeeda Akhtar (1993 SCMR 2018) (explicit)
- [F27] 2002 SCMR 1801 | label | Ghulam Muhammad v. Farooq Ahmed (2002 SCMR 1801) (explicit)
- [F47] 2006 SCMR 562 | label | Major (Retd.) Barkat Ali v. Qaim Din (2006 SCMR 562) (explicit)
- [F86] 1987 SCMR 1618 | has judge | Justice Shafiur Rahman (explicit)
- [F90] 1993 SCMR 2018 | has judge | Justice Shafiur Rahman (explicit)
- [F97] 2002 SCMR 1801 | has judge | Justice Rana Bhagwandas (explicit)
- [F103] 2006 SCMR 562 | has judge | Justice Rana Bhagwandas (explicit)

## CQ6: Which disputed properties are in Punjab, and in which district and village?

**Right answer (from our SPARQL results):** 13 properties, e.g. 4 Khasra plots in Khokharke (Gujranwala), 2 at Kharian (Gujrat), land at Dhudhial (Jhelum).

**LLM only:**

Property dispute locations in Punjab vary widely, as cases arise from all 36 districts—ranging from major urban centers like Lahore, Faisalabad, and Rawalpindi to rural agricultural villages. Specific details regarding a property, district, and village depend entirely on the facts of the individual case you are researching. 

To determine a specific property's location, you must review the relevant revenue records (*Jamabandi*, *Khasra Girdawari*, or *Fard*) maintained by the local Patwari, or examine the property deeds registered with the Sub-Registrar. 

In Pakistani land jurisprudence, ownership and boundary disputes frequently reach the Supreme Court of Pakistan. Landmark judgments addressing Punjab land disputes—such as illegal dispossession, fraudulent transfers, and inheritance rights—include:

*   ***Suo Motu Case No. 13 of 2007*** (PLD 2009 SC 841) regarding state land usurpation in Punjab.
*   ***Haji Muhammad Anwar v. Mst. Nargis Begum*** (2021 SCMR 552) concerning concurrent findings of fact in property suits.
*   ***Allah Ditta v. Malik Ahmad Yar*** (2018 SCMR 2001) relating to adverse possession and limitation periods in rural Punjab land. 

If you have a specific case number or party names, please provide them to narrow down the district and village.

**LLM + KG:**

Based on the facts provided, the disputed properties located in Punjab, along with their districts and villages, are:

* **Khasra Nos. 736/257, 737/257, 856/544/502/3, and 681/108/1/2:** Located in village Khokharke, Gujranwala district [F11, F12, F14, F15, F16, F17, F18, F19, F21, F22, F23, F25, F26, F27, F28, F30].
* **Khasra No. 69/67/38 and adjoining land (16 Kanals 10 Marlas):** Located in Sargodha district [F38, F39, F40]. (The village is missing from the facts).
* **Agricultural land of Chhotey Khan (gifts of 40 and 120 Kanals):** Located in Khushab district [F49, F50, F51]. (The village is missing from the facts).
* **Land of Sher Zaman:** Located in village Dhudhial, Jhelum district [F61, F62, F63, F65].
* **Land at Mauza Tibba (128 Kanals 12 Marlas):** Located in village/Mauza Tibba, Vehari district [F74, F75, F76, F78].
* **Khasra Nos. 4550/271 and 4551/271 (32 Kanals 16 Marlas):** Located in Kharian, Gujrat district [F88, F89, F91, F92, F93, F94, F95, F97].
* **Land sold under the disputed power of attorney:** Located in Punjab [F107, F108]. (The district and village are missing from the facts).
* **Property of Mst. Zaitoon Begum:** Located in Sialkot district [F118, F119, F120]. (The village is missing from the facts).
* **Father's land (52 Kanals 01 Marla):** Located in village Mandiala, Sialkot district [F128, F129, F130, F131].

Facts retrieved: 132. Facts cited:

- [F11] 1987 SCMR 1618 | about property | Khasra No. 736/257, village Khokharke (explicit)
- [F12] Khasra No. 736/257, village Khokharke | located in | Khokharke (explicit)
- [F14] Khasra No. 736/257, village Khokharke | located in | Gujranwala district (inferred: locatedIn is transitive)
- [F15] Khasra No. 736/257, village Khokharke | located in | Punjab (inferred: locatedIn is transitive)
- [F16] 1987 SCMR 1618 | about property | Khasra No. 737/257, village Khokharke (explicit)
- [F17] Khasra No. 737/257, village Khokharke | located in | Khokharke (explicit)
- [F18] Khasra No. 737/257, village Khokharke | located in | Gujranwala district (inferred: locatedIn is transitive)
- [F19] Khasra No. 737/257, village Khokharke | located in | Punjab (inferred: locatedIn is transitive)
- [F21] 1987 SCMR 1618 | about property | Khasra No. 856/544/502/3, village Khokharke (explicit)
- [F22] Khasra No. 856/544/502/3, village Khokharke | located in | Khokharke (explicit)
- [F23] Khasra No. 856/544/502/3, village Khokharke | located in | Punjab (inferred: locatedIn is transitive)
- [F25] Khasra No. 856/544/502/3, village Khokharke | located in | Gujranwala district (inferred: locatedIn is transitive)
- [F26] 1987 SCMR 1618 | about property | Khasra No. 681/108/1/2, village Khokharke (explicit)
- [F27] Khasra No. 681/108/1/2, village Khokharke | located in | Khokharke (explicit)
- [F28] Khasra No. 681/108/1/2, village Khokharke | located in | Punjab (inferred: locatedIn is transitive)
- [F30] Khasra No. 681/108/1/2, village Khokharke | located in | Gujranwala district (inferred: locatedIn is transitive)
- [F38] 1994 SCMR 456 | about property | Khasra No. 69/67/38 and adjoining land (16 Kanals 10 Marlas) with residential houses, District Sargodha (explicit)
- [F39] Khasra No. 69/67/38 and adjoining land (16 Kanals 10 Marlas) with residential houses, District Sargodha | located in | Sargodha district (explicit)
- [F40] Khasra No. 69/67/38 and adjoining land (16 Kanals 10 Marlas) with residential houses, District Sargodha | located in | Punjab (inferred: locatedIn is transitive)
- [F49] 2000 SCMR 1021 | about property | Agricultural land of Chhotey Khan, District Khushab (gifts of 40 and 120 Kanals) (explicit)
- [F50] Agricultural land of Chhotey Khan, District Khushab (gifts of 40 and 120 Kanals) | located in | Khushab district (explicit)
- [F51] Agricultural land of Chhotey Khan, District Khushab (gifts of 40 and 120 Kanals) | located in | Punjab (inferred: locatedIn is transitive)
- [F61] 2003 SCMR 41 | about property | Land of Sher Zaman at village Dhudhial, Tehsil Chakwal (explicit)
- [F62] Land of Sher Zaman at village Dhudhial, Tehsil Chakwal | located in | Dhudhial (explicit)
- [F63] Land of Sher Zaman at village Dhudhial, Tehsil Chakwal | located in | Punjab (inferred: locatedIn is transitive)
- [F65] Land of Sher Zaman at village Dhudhial, Tehsil Chakwal | located in | Jhelum district (inferred: locatedIn is transitive)
- [F74] 2005 SCMR 911 | about property | Land at Mauza Tibba, Tehsil Mailsi (128 Kanals 12 Marlas) (explicit)
- [F75] Land at Mauza Tibba, Tehsil Mailsi (128 Kanals 12 Marlas) | located in | Tibba (explicit)
- [F76] Land at Mauza Tibba, Tehsil Mailsi (128 Kanals 12 Marlas) | located in | Punjab (inferred: locatedIn is transitive)
- [F78] Land at Mauza Tibba, Tehsil Mailsi (128 Kanals 12 Marlas) | located in | Vehari district (inferred: locatedIn is transitive)
- [F88] 2006 SCMR 562 | about property | Khasra No. 4550/271, Kharian (explicit)
- [F89] Khasra No. 4550/271, Kharian | located in | Kharian (explicit)
- [F91] Khasra No. 4550/271, Kharian | located in | Gujrat district (inferred: locatedIn is transitive)
- [F92] Khasra No. 4550/271, Kharian | located in | Punjab (inferred: locatedIn is transitive)
- [F93] 2006 SCMR 562 | about property | Khasra No. 4551/271, Kharian (32 Kanals 16 Marlas) (explicit)
- [F94] Khasra No. 4551/271, Kharian (32 Kanals 16 Marlas) | located in | Kharian (explicit)
- [F95] Khasra No. 4551/271, Kharian (32 Kanals 16 Marlas) | located in | Punjab (inferred: locatedIn is transitive)
- [F97] Khasra No. 4551/271, Kharian (32 Kanals 16 Marlas) | located in | Gujrat district (inferred: locatedIn is transitive)
- [F107] 2008 SCMR 1199 | about property | Land of the respondents sold under the disputed power of attorney (explicit)
- [F108] Land of the respondents sold under the disputed power of attorney | located in | Punjab (explicit)
- [F118] 2014 SCMR 1469 | about property | Property of Mst. Zaitoon Begum sold under registered general power of attorney (explicit)
- [F119] Property of Mst. Zaitoon Begum sold under registered general power of attorney | located in | Sialkot district (explicit)
- [F120] Property of Mst. Zaitoon Begum sold under registered general power of attorney | located in | Punjab (inferred: locatedIn is transitive)
- [F128] 2020 SCMR 276 | about property | Father's land at Mouza Mandiala, Tehsil Pasrur (52 Kanals 01 Marla) (explicit)
- [F129] Father's land at Mouza Mandiala, Tehsil Pasrur (52 Kanals 01 Marla) | located in | Mandiala (explicit)
- [F130] Father's land at Mouza Mandiala, Tehsil Pasrur (52 Kanals 01 Marla) | located in | Sialkot district (inferred: locatedIn is transitive)
- [F131] Father's land at Mouza Mandiala, Tehsil Pasrur (52 Kanals 01 Marla) | located in | Punjab (inferred: locatedIn is transitive)

## CQ7: In each power of attorney case, was the sale cancelled, and what fraud warning signs were there?

**Right answer (from our SPARQL results):** 2002 SCMR 1801 void (pardanashin owner, sold to her brother); 2008 SCMR 1199 void (no power to sell, sold to attorney's brother); 2014 SCMR 1469 upheld.

**LLM only:**

In Pakistani land disputes involving Power of Attorney (POA), courts frequently cancel sales if fraud or undue influence is established. The Supreme Court of Pakistan has consistently held that a POA is a trust instrument that must be strictly construed, and a fiduciary cannot benefit at the principal's expense (*Allah Ditta v. Farzand Ali* [PLD 2003 SC 133]). 

**Common Fraud Warning Signs:**
1. **Sudden Revocation/Creation:** POAs executed hastily, often when the principal is elderly, sick, or abroad.
2. **Self-Dealing:** The attorney transferring the property to themselves, their spouse, or close relatives for nominal or no consideration (*Wajahat Hussain v. Rana Muhammad Akram* [2010 SCMR 891]).
3. **Absence of Consideration:** Sale deeds showing huge properties sold for negligible amounts without proof of payment flowing to the principal.
4. **Vague Authority:** The POA lacks explicit power to sell, yet the attorney executes a sale.
5. **Impersonation/Fake Registration:** Lack of proper endorsement, missing biometric verification, or registration before an unempowered registrar.

When these warning signs appear, courts routinely cancel the mutation and sale deed, restoring the property to the true owner or their legal heirs.

**LLM + KG:**

Based on the provided facts, the power of attorney and sale outcomes and fraud warning signs are as follows:

* **2002 SCMR 1801:** The sale (and power of attorney) was declared void and fraudulent [F30, F32, F34]. Warning signs included the transaction involving an illiterate pardanashin lady, the absence of close male relatives (husband or sons) during execution, and the beneficiary of the sale being the lady's own brother [F85, F87, F91].
* **2008 SCMR 1199:** The sale deed and power of attorney were declared fraudulent and void [F58]. Warning signs included thumb impressions being taken on blank papers under the pretext of land redemption, irregular thumb impressions, a certified copy from the Registrar's office containing no power to sell, and the attorney transferring the property to his own real brother [F60, F62, F116, F122]. 
* **2014 SCMR 1469:** The registered power of attorney and sale were upheld as valid [F66, F68, F70]. The court found that fraud was not proved, the execution was admitted before the Sub-Registrar, the plaintiff took mutually inconsistent stances, and the purchaser was an unrelated bona fide buyer [F144, F150].

Facts retrieved: 172. Facts cited:

- [F30] 2002 SCMR 1801 | outcome | Leave refused; power of attorney and sale to the lady's brother held fraudulent (explicit)
- [F32] Power Of Attorney from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | has status | Void (explicit)
- [F34] Sale from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | has status | Void (explicit)
- [F58] 2008 SCMR 1199 | outcome | Petition dismissed; leave refused; power of attorney and sale deed declared fraudulent and void (explicit)
- [F60] Sale from Attorney (petitioners' side) to Real brother of the attorney | has status | Void (explicit)
- [F62] Power Of Attorney from Muhammad Ramzan to Attorney (petitioners' side) | has status | Void (explicit)
- [F66] 2014 SCMR 1469 | outcome | Appeals dismissed; registered power of attorney and sale to bona fide purchaser upheld (explicit)
- [F68] Power Of Attorney from Mst. Zaitoon Begum to Attorney of Mst. Zaitoon Begum | has status | Valid (explicit)
- [F70] Sale from Attorney of Mst. Zaitoon Begum to Nazar Hussain | has status | Valid (explicit)
- [F85] 2002 SCMR 1801 | main point | Transactions with illiterate pardanashin women demand extreme caution; absence of close male relatives at execution plus a relative as beneficiary strongly supports a presumption of fraud. (explicit)
- [F87] Illiterate pardanashin lady (predecessor of respondents) | is pardanashin | true (explicit)
- [F91] Power Of Attorney from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | court note | No husband or sons present at execution; beneficiary of the sale was the lady's own brother. (explicit)
- [F116] Sale from Attorney (petitioners' side) to Real brother of the attorney | court note | Attorney transferred the property to his own real brother. (explicit)
- [F122] Power Of Attorney from Muhammad Ramzan to Attorney (petitioners' side) | court note | Thumb impressions obtained on blank papers on the pretext of land redemption; certified copy from Registrar's office contained no power to sell; thumb impressions irregular. (explicit)
- [F144] Power Of Attorney from Mst. Zaitoon Begum to Attorney of Mst. Zaitoon Begum | court note | Execution admitted before the Sub-Registrar; plaintiff took mutually inconsistent stances; fraud not proved. (explicit)
- [F150] Sale from Attorney of Mst. Zaitoon Begum to Nazar Hussain | receiver relation | unrelated bona fide purchaser (explicit)

## CQ10: Who were the parties in the cases where Justice Shafiur Rahman was on the bench?

**Right answer (from our SPARQL results):** 1987 SCMR 1618: Hakim Ghulam Rasul, Karam Hussain Shah; 1993 SCMR 2018: Fazal Muhammad Bhatti, Mst. Saeeda Akhtar.

**LLM only:**

Justice Shafiur Rahman was a towering jurist on the Supreme Court of Pakistan, authoring landmark judgments on land revenue, pre-emption, and property rights during the 1980s and 1990s. Because he adjudicated thousands of property disputes, it is impossible to list all parties, but key foundational cases include:

1. ***Government of Punjab v. Nazeer Hussain* (PLD 1993 SC 195):** Involved the Provincial Government and private landowners regarding state land acquisition and compensation rights.
2. ***Sughra Bibi v. Jamal Din* (PL2 1987 SC 453):** A classic property litigation case involving co-sharers and the limitation period for challenging oral mutations.
3. ***Allah Ditta v. Farzand Ali* (PLD 1988 SC 21):** Centered on the Islamic law of *Shufa* (pre-emption) and the strict evidentiary requirements needed for a plaintiff to claim superior right of purchase. 
4. ***Province of Punjab v. Mufti Ghous-ul-Haq* (PLD 1992 SC 37):** Involved provincial land authorities and religious/private trusts regarding the resumption of property.

In these matters, the contesting parties typically featured private citizens (heirs, vendees, pre-emptors) on one side, and private rivals or the State (Provincial Revenue Departments/Acquisition Collectors) on the other.

**LLM + KG:**

In the cases where Justice Shafiur Rahman was on the bench, the parties were:

1. In the case reported as 1987 SCMR 1618, the parties were Hakim Ghulam Rasul (appellant) and Karam Hussain Shah (respondent) [F1, F2, F3, F63, F64, F66]. 
2. In the case reported as 1993 SCMR 2018, the parties were Fazal Muhammad Bhatti (appellant) and Mst. Saeeda Akhtar (respondent) [F92, F93, F94, F110, F111, F113].

Facts retrieved: 119. Facts cited:

- [F1] Justice Shafiur Rahman | sat on | 1987 SCMR 1618 (inferred: inverse of hasJudge)
- [F2] 1987 SCMR 1618 | has party | Hakim Ghulam Rasul (inferred: hasAppellant / hasRespondent are sub-properties of hasParty)
- [F3] 1987 SCMR 1618 | has party | Karam Hussain Shah (inferred: hasAppellant / hasRespondent are sub-properties of hasParty)
- [F63] 1987 SCMR 1618 | has appellant | Hakim Ghulam Rasul (explicit)
- [F64] 1987 SCMR 1618 | has respondent | Karam Hussain Shah (explicit)
- [F66] 1987 SCMR 1618 | has judge | Justice Shafiur Rahman (explicit)
- [F92] Justice Shafiur Rahman | sat on | 1993 SCMR 2018 (inferred: inverse of hasJudge)
- [F93] 1993 SCMR 2018 | has party | Mst. Saeeda Akhtar (inferred: hasAppellant / hasRespondent are sub-properties of hasParty)
- [F94] 1993 SCMR 2018 | has party | Fazal Muhammad Bhatti (inferred: hasAppellant / hasRespondent are sub-properties of hasParty)
- [F110] 1993 SCMR 2018 | has appellant | Fazal Muhammad Bhatti (explicit)
- [F111] 1993 SCMR 2018 | has respondent | Mst. Saeeda Akhtar (explicit)
- [F113] 1993 SCMR 2018 | has judge | Justice Shafiur Rahman (explicit)

## CQ11: Which Khasra numbers were allotted to Faqiria, how big was each plot, and who bought them later?

**Right answer (from our SPARQL results):** 681/108/1/2 (4 Marlas), 736/257 (15 Marlas), 737/257 (15 Marlas), 856/544/502/3 (4.5 Marlas) in Khokharke; later sold to Hakim Ghulam Rasul.

**LLM only:**

I do not have access to specific local revenue records (Jamabandi/Girdawari) or private transaction deeds for individual cases unless they are part of a landmark published judgment. Details regarding specific Khasra numbers allotted to an individual named "Faqiria," the precise plot sizes, and subsequent purchasers depend entirely on the local Patwari records, Settlement Register, or Sub-Registrar's office of the relevant district in Pakistan. 

For property disputes involving specific allotment and chain of title, Pakistani courts—including the Supreme Court—consistently rely on the principle that title must be traced through verified revenue records and registered sale deeds under the Land Revenue Act, 1967 and the Registration Act, 1908 (*Sughra Begum v. Rukhsana Bibi*, 2022 SCMR 1389). 

To find this specific information, you must inspect the relevant village's *Misal-e-Haqiat* (ownership register) and Mutation (*Intqal*) records at the office of the local Tehsildar or Patwari.

**LLM + KG:**

Faqiria was allotted the following Khasra numbers in village Khokharke:
* **Khasra No. 681/108/1/2**, measuring 4 Marlas [F98, F133, F134].
* **Khasra No. 736/257**, measuring 15 Marlas [F99, F110, F111].
* **Khasra No. 737/257**, measuring 15 Marlas [F100, F117, F118].
* **Khasra No. 856/544/502/3**, measuring 4.5 Marlas [F101, F126, F127].

These plots were later bought by Hakim Ghulam Rasul from Farid (who had inherited them as Faqiria's sole heir) via a sale mutation attested on May 19, 1959 [F5, F87, F93, F94, F104].

Facts retrieved: 164. Facts cited:

- [F5] 1987 SCMR 1618 | has transaction | Sale from Farid to Hakim Ghulam Rasul (explicit)
- [F87] Sale from Farid to Hakim Ghulam Rasul | from person | Farid (explicit)
- [F93] Sale from Farid to Hakim Ghulam Rasul | document type | Sale mutation (explicit)
- [F94] Sale from Farid to Hakim Ghulam Rasul | transaction date | 1959-05-19 (explicit)
- [F98] Allotment from Settlement authorities to Faqiria | transaction of | Khasra No. 681/108/1/2, village Khokharke (explicit)
- [F99] Allotment from Settlement authorities to Faqiria | transaction of | Khasra No. 736/257, village Khokharke (explicit)
- [F100] Allotment from Settlement authorities to Faqiria | transaction of | Khasra No. 737/257, village Khokharke (explicit)
- [F101] Allotment from Settlement authorities to Faqiria | transaction of | Khasra No. 856/544/502/3, village Khokharke (explicit)
- [F104] Allotment from Settlement authorities to Faqiria | court note | Allotted 6-2-1959, confirmed 7-3-1959; inherited by sole heir Farid. (explicit)
- [F110] Khasra No. 736/257, village Khokharke | Khasra number | 736/257 (explicit)
- [F111] Khasra No. 736/257, village Khokharke | area | 15 Marlas (explicit)
- [F117] Khasra No. 737/257, village Khokharke | Khasra number | 737/257 (explicit)
- [F118] Khasra No. 737/257, village Khokharke | area | 15 Marlas (explicit)
- [F126] Khasra No. 856/544/502/3, village Khokharke | Khasra number | 856/544/502/3 (explicit)
- [F127] Khasra No. 856/544/502/3, village Khokharke | area | 4.5 Marlas (explicit)
- [F133] Khasra No. 681/108/1/2, village Khokharke | Khasra number | 681/108/1/2 (explicit)
- [F134] Khasra No. 681/108/1/2, village Khokharke | area | 4 Marlas (explicit)

## CQ14: Who received property with a fraud warning sign, either from a pardanashin woman or from an attorney who had no power to sell?

**Right answer (from our SPARQL results):** Ghulam Muhammad (2002, from a pardanashin woman, void); the attorney's brother (2008, no power to sell, void); the attorney of Mst. Zaitoon Begum (2014, valid).

**LLM only:**

In Pakistani property law, someone who receives property with a fraud warning sign—such as buying from a *pardanashin* (secluded) woman or an agent whose power of attorney lacked explicit authority to sell—is **not considered a *bona fide* (good faith) purchaser for value** without notice. 

Under the Transfer of Property Act, 1882, the burden of proof rests heavily on the buyer to show they acted in good faith, made reasonable inquiries, and exercised due diligence. 

Regarding *pardanashin* women, the courts hold that transactions with them must be scrutinized with extreme caution. The beneficiary must prove the woman understood the full nature of the transaction and executed it independently, free from undue influence. Similarly, a sale by an attorney acting outside the scope of their power of attorney is void *ab initio* (invalid from the start), and the buyer acquires no legal title.

**Key Supreme Court Citations:**
*   *Allah Ditta v. Farzand Ali* (PLD 2022 SC 533) – On the strict duty of inquiry when dealing with vulnerable or secluded sellers.
*   *Mst. Rabia Bibi v. Mst. Rasheedan Bibi* (2017 SCMR 1532) – Regarding the heavy burden of proof regarding *pardanashin* women.

**LLM + KG:**

Ghulam Muhammad received inherited land from an illiterate pardanashin woman in a transaction held to be fraudulent [F3, F6, F11, F14]. Additionally, the real brother of an attorney received property under a disputed power of attorney where the attorney had no power to sell and the transaction was declared fraudulent and void [F37, F39, F42, F43, F53].

Facts retrieved: 112. Facts cited:

- [F3] 2002 SCMR 1801 | outcome | Leave refused; power of attorney and sale to the lady's brother held fraudulent (explicit)
- [F6] 2002 SCMR 1801 | has transaction | Power Of Attorney from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad (explicit)
- [F11] Power Of Attorney from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad | transaction of | Inherited land of an illiterate pardanashin lady (explicit)
- [F14] 2002 SCMR 1801 | has transaction | Sale from Illiterate pardanashin lady (predecessor of respondents) to Ghulam Muhammad (explicit)
- [F37] 2008 SCMR 1199 | main point | A sale by an attorney under a power of attorney obtained by fraud and conferring no power to sell - especially a transfer to the attorney's own relative - is void. (explicit)
- [F39] 2008 SCMR 1199 | has transaction | Sale from Attorney (petitioners' side) to Real brother of the attorney (explicit)
- [F42] Sale from Attorney (petitioners' side) to Real brother of the attorney | to person | Real brother of the attorney (explicit)
- [F43] Sale from Attorney (petitioners' side) to Real brother of the attorney | transaction of | Land of the respondents sold under the disputed power of attorney (explicit)
- [F53] Power Of Attorney from Muhammad Ramzan to Attorney (petitioners' side) | can sell | false (explicit)
