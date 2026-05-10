import pandas as pd

def extrair():
    pedidos = pd.read_csv("archive/olist_orders_dataset.csv")
    itens = pd.read_csv("archive/olist_order_items_dataset.csv")
    clientes = pd.read_csv("archive/olist_customers_dataset.csv")
    produtos = pd.read_csv("archive/olist_products_dataset.csv")
    categorias = pd.read_csv("archive/product_category_name_translation.csv")
    return pedidos, itens, clientes, produtos, categorias

def transformar(pedidos, itens, clientes, produtos, categorias):
    df = pedidos.merge(itens, on="order_id", how="inner")
    df = df.merge(clientes, on="customer_id", how="inner")
    produtos_cat = produtos.merge(categorias, on="product_category_name", how="left")
    df = df.merge(produtos_cat[["product_id", "product_category_name_english"]], on="product_id", how="left")
    return df

def analisar(df):
    print("=== RELATÓRIO OLIST ===")
    print(f"Total de itens vendidos: {len(df)}")
    print(f"Receita total: R$ {df['price'].sum():,.2f}")

    print("\nTop 10 estados por volume:")
    print(df.groupby("customer_state")["price"].count().sort_values(ascending=False).head(10))

    print("\nTop 10 estados por ticket médio:")
    print(df.groupby("customer_state")["price"].mean().sort_values(ascending=False).head(10))

    print("\nTop 10 categorias por receita:")
    print(df.groupby("product_category_name_english")["price"].sum().sort_values(ascending=False).head(10))

def exportar(df):
    df.to_csv("relatorio_olist.csv", index=False, encoding="utf-8-sig")
    print("\nRelatório exportado com sucesso.")

# PIPELINE
pedidos, itens, clientes, produtos, categorias = extrair()
df = transformar(pedidos, itens, clientes, produtos, categorias)
analisar(df)
exportar(df)