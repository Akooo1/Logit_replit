DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'bid_status') THEN
        CREATE TYPE bid_status AS ENUM ('PENDING', 'ACCEPTED', 'REJECTED');
    END IF;
END $$;

CREATE TABLE IF NOT EXISTS bids (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    load_id UUID NOT NULL,
    carrier_id UUID NOT NULL,
    bid_price NUMERIC(14,2) NOT NULL CHECK (bid_price >= 0),
    status bid_status NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_bids_load
        FOREIGN KEY (load_id)
        REFERENCES loads(id)
        ON DELETE CASCADE,
    CONSTRAINT fk_bids_carrier
        FOREIGN KEY (carrier_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TRIGGER trg_bids_set_updated_at
BEFORE UPDATE ON bids
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();
