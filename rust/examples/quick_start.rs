use crawlora_coingecko::{Client, CoingeckoCoinParams, ModelCoingeckoCoinResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .coingecko
        .coin(CoingeckoCoinParams {
            id: Some("bitcoin".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelCoingeckoCoinResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
