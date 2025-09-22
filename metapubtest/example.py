from metapub import PubMedFetcher
import csv

fetch = PubMedFetcher()

query = '("paracetamol") AND ("abortion[mesh:noexp]")'
pmids = fetch.pmids_for_query(query, retmax=1000)
valid_pmids = [pmid for pmid in pmids if pmid is not None]

with open("mesh_openaccess_articles.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["PMID", "Title", "Journal", "PubDate", "URL", "MeSH Terms"])

    for pmid in valid_pmids:
        article = fetch.article_by_pmid(pmid)

        # format MeSH terms into a readable string
        mesh_dict = article.mesh or {}
        mesh_terms = []
        for ui, info in mesh_dict.items():
            desc = info.get('descriptor_name')
            major = info.get('descriptor_major_topic', False)
            quals = info.get('qualifiers', [])
            qual_str = ", ".join([q.get('qualifier_name', '') for q in quals]) if quals else ""
            part = desc + (" *" if major else "")
            if qual_str:
                part += f" [{qual_str}]"
            mesh_terms.append(part)
        mesh_str = "; ".join(mesh_terms)

        writer.writerow([
            pmid,
            getattr(article, "title", ""),
            getattr(article, "journal", ""),
            getattr(article, "pubdate", ""),
            getattr(article, "url", ""),
            mesh_str
        ])
print("Done.")
