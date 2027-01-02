{
    "content": "香奈儿（Chanel）女士香水5号香水 粉邂逅柔情淡香水EDT 粉邂逅淡香水35ml",
    "result_list": [
        {"text": "粉邂逅淡香水35ml", "start": 32, "end": 42}
    ],
    "prompt": "类别"
}


{
    "content": "小米12S Ultra 骁龙8+旗舰处理器 徕卡光学镜头 2K超视感屏 120Hz高刷 67W快充 12GB+512GB 经典黑 5G手机",
    "result_list": [{"text": "12GB", "start": 50, "end": 54}],
    "prompt": "运行内存"
}


python external_lib/uie_pytorch/doccano.py --doccano_file ./data/uie/raw/doccano.jsonl --task_type ext --save_dir ./data/uie/processed --splits 0.8 0.1 0.1

python external_lib/uie_pytorch/finetune.py --train_path "./data/uie/processed/train.txt" --dev_path "./data/uie/processed/dev.txt" --save_dir "./checkpoint/uie" --learning_rate 1e-5 --batch_size 16 --max_seq_len 512 --num_epochs 100 --model "./pretrained/uie_base_pytorch"  --seed 1000  --logging_steps 10  --valid_steps 100 --device "gpu" --early_stopping